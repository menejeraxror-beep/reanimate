#!/bin/bash
# Bull Meat Instagram ulanishini o'rnatadi yoki yangilaydi.
set -e
cd "$(dirname "$0")"

ENVF=sozlama.env
[ -f $ENVF ] || echo "IG_TOKEN=" > $ENVF
sed -i 's/\r$//' $ENVF

IP=$(curl -s --max-time 5 http://169.254.169.254/metadata/v1/interfaces/public/0/ipv4/address || true)
[ -n "$IP" ] || IP=$(hostname -I | awk '{print $1}')
HOST="${IP//./-}.sslip.io"

grep -q '^MCP_SECRET=.\{24,\}' $ENVF || { sed -i '/^MCP_SECRET=/d' $ENVF; echo "MCP_SECRET=$(openssl rand -hex 24)" >> $ENVF; }
sed -i '/^PUBLIC_HOST=/d' $ENVF; echo "PUBLIC_HOST=$HOST" >> $ENVF
chmod 600 $ENVF

if ! grep -q '^IG_TOKEN=.\{20,\}' $ENVF && [ ! -f data/token.json ]; then
  echo "XATO: $ENVF faylida IG_TOKEN bo'sh. Meta'dan olgan tokenni WinSCP orqali sozlama.env fayliga yozing va qayta ishga tushiring."
  exit 1
fi

mkdir -p data caddy_data
if command -v ufw >/dev/null && ufw status | grep -q "Status: active"; then ufw allow 80/tcp >/dev/null; ufw allow 443/tcp >/dev/null; fi

docker network create bm-ig >/dev/null 2>&1 || true
docker build -q -t bullmeat-ig . >/dev/null
docker rm -f bm-ig bm-caddy >/dev/null 2>&1 || true
docker run -d --name bm-ig --restart always --network bm-ig --network-alias app --env-file $ENVF -v "$PWD/data:/app/data" bullmeat-ig >/dev/null
docker run -d --name bm-caddy --restart always --network bm-ig -p 80:80 -p 443:443 -e PUBLIC_HOST="$HOST" -v "$PWD/Caddyfile:/etc/caddy/Caddyfile:ro" -v "$PWD/caddy_data:/data" caddy:2 >/dev/null
docker image prune -f >/dev/null

sleep 8
docker logs --tail 5 bm-ig
SECRET=$(grep '^MCP_SECRET=' $ENVF | cut -d= -f2 | tr -d '\r')
echo
echo "TAYYOR. Claude'ga qo'shiladigan manzil (hech kimga bermang):"
echo "https://$HOST/$SECRET/mcp"
