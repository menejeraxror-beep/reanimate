"""Bull Meat Instagram MCP server.

Claude'ni Bull Meat Instagram akkauntiga ulaydi: profil, postlar,
Direct suhbatlarini o'qish va Direct'ga javob yozish.

Sozlamalar (.env faylidan):
  IG_TOKEN    - Meta'dan olingan Instagram access token (faqat birinchi ishga tushishda)
  MCP_SECRET  - URL ichidagi maxfiy qism (ornat.sh o'zi yaratadi)
  PUBLIC_HOST - masalan 164-90-204-128.sslip.io
"""

import json
import os
import pathlib
import time

import httpx
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

API = os.environ.get("IG_API_BASE", "https://graph.instagram.com/v21.0")
REFRESH_URL = os.environ.get("IG_REFRESH_URL", "https://graph.instagram.com/refresh_access_token")
DATA = pathlib.Path(os.environ.get("DATA_DIR", "/app/data"))
TOKEN_FILE = DATA / "token.json"
REFRESH_EVERY = 7 * 24 * 3600  # token 60 kun yashaydi, har 7 kunda yangilaymiz

SECRET = os.environ.get("MCP_SECRET", "").strip()
if len(SECRET) < 24:
    raise SystemExit("MCP_SECRET kamida 24 belgi bo'lishi kerak (ornat.sh uni o'zi yaratadi).")

PUBLIC_HOST = os.environ.get("PUBLIC_HOST", "").strip()
allowed = ["localhost", "localhost:8000", "127.0.0.1:8000", "app:8000"]
if PUBLIC_HOST:
    allowed += [PUBLIC_HOST, PUBLIC_HOST + ":443"]

mcp = FastMCP(
    "Bull Meat Instagram",
    instructions=(
        "Bull Meat Instagram akkaunti. Direct'ga javob yuborishdan oldin har doim "
        "matnni egasiga ko'rsating va u aniq 'yubor' deb tasdiqlagandan keyingina yuboring."
    ),
    host="0.0.0.0",
    port=8000,
    streamable_http_path=f"/{SECRET}/mcp",
    stateless_http=True,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=allowed,
        allowed_origins=["https://claude.ai", "https://claude.com"],
    ),
)


# ---------- token ----------

def _load_token() -> dict:
    DATA.mkdir(parents=True, exist_ok=True)
    if TOKEN_FILE.exists():
        return json.loads(TOKEN_FILE.read_text())
    tok = os.environ.get("IG_TOKEN", "").strip()
    if not tok:
        raise RuntimeError("Token yo'q: .env faylida IG_TOKEN ni to'ldiring.")
    data = {"token": tok, "refreshed": time.time()}
    _save_token(data)
    return data


def _save_token(data: dict) -> None:
    tmp = TOKEN_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data))
    os.chmod(tmp, 0o600)
    tmp.replace(TOKEN_FILE)


def _token(client: httpx.Client) -> str:
    data = _load_token()
    if time.time() - data.get("refreshed", 0) > REFRESH_EVERY:
        r = client.get(REFRESH_URL, params={"grant_type": "ig_refresh_token", "access_token": data["token"]})
        if r.status_code == 200 and r.json().get("access_token"):
            data = {"token": r.json()["access_token"], "refreshed": time.time()}
            _save_token(data)
    return data["token"]


def _call(method: str, path: str, params: dict | None = None, body: dict | None = None) -> dict:
    with httpx.Client(timeout=30) as client:
        headers = {"Authorization": f"Bearer {_token(client)}"}
        r = client.request(method, f"{API}/{path.lstrip('/')}", params=params, json=body, headers=headers)
    try:
        data = r.json()
    except ValueError:
        data = {"raw": r.text[:500]}
    if r.status_code >= 400 or "error" in data:
        err = data.get("error", {}) if isinstance(data, dict) else {}
        msg = err.get("message") or str(data)[:500]
        raise RuntimeError(f"Instagram xatosi ({r.status_code}): {msg}")
    return data


# ---------- tools ----------

@mcp.tool()
def instagram_profile() -> dict:
    """Bull Meat Instagram profile: username, name, followers and post count."""
    return _call("GET", "me", {"fields": "user_id,username,name,followers_count,follows_count,media_count"})


@mcp.tool()
def recent_posts(limit: int = 20) -> list[dict]:
    """Latest posts and Reels with caption, type, date, likes, comments and link.
    Use this to see which content works and which does not."""
    limit = max(1, min(limit, 50))
    data = _call("GET", "me/media", {
        "fields": "id,caption,media_type,timestamp,like_count,comments_count,permalink",
        "limit": limit,
    })
    return data.get("data", [])


@mcp.tool()
def direct_conversations(limit: int = 20) -> list[dict]:
    """List recent Instagram Direct conversations (newest first) with the other person
    and the last message. Read-only."""
    limit = max(1, min(limit, 50))
    data = _call("GET", "me/conversations", {
        "platform": "instagram",
        "fields": "id,updated_time,participants,messages.limit(1){message,from,created_time}",
        "limit": limit,
    })
    return data.get("data", [])


@mcp.tool()
def direct_messages(conversation_id: str, limit: int = 20) -> list[dict]:
    """Read the messages of one Direct conversation (newest first). Read-only.
    conversation_id comes from direct_conversations."""
    limit = max(1, min(limit, 50))
    data = _call("GET", conversation_id, {
        "fields": f"messages.limit({limit}){{id,created_time,from,to,message}}",
    })
    return data.get("messages", {}).get("data", [])


@mcp.tool()
def direct_reply(recipient_id: str, text: str) -> dict:
    """Send a Direct message reply to a customer.
    ONLY call this after the business owner has seen the exact text and explicitly
    approved it (said "yubor"). recipient_id is the customer's id from the
    conversation's participants / message 'from' field (not the business's own id).
    Instagram only allows replies within 24 hours of the customer's last message."""
    text = text.strip()
    if not text:
        raise RuntimeError("Bo'sh xabar yuborilmaydi.")
    if len(text) > 1000:
        raise RuntimeError("Xabar 1000 belgidan uzun bo'lmasin.")
    return _call("POST", "me/messages", body={"recipient": {"id": recipient_id}, "message": {"text": text}})


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
