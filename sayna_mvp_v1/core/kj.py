import asyncio
from websockets.asyncio.server import serve

async def handler(websocket):
    print("Client connected")
    await asyncio.Future()  # keep connection open

async def main():
    async with serve(handler, "0.0.0.0", 8765):
        print("Server listening on ws://0.0.0.0:8765")
        await asyncio.Future()

asyncio.run(main())