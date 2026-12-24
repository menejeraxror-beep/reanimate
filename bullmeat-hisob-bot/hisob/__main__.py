import asyncio
import sys

from .app import main

asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "config.json"))
