import asyncio

import websockets

clients = {}


async def safe_send(websocket, message):
    try:
        await websocket.send(message)
    except websockets.ConnectionClosed:
        pass


async def broadcast(message):
    targets = list(clients)
    if targets:
        await asyncio.gather(*(safe_send(ws, message) for ws in targets))


async def handle_command(websocket, message):
    command, _, argument = message.partition(" ")
    command = command.lower()

    if command == "/echo":
        await safe_send(websocket, argument.upper())
    elif command == "/users":
        names = ", ".join(clients.values())
        await safe_send(websocket, f"Online users ({len(clients)}): {names}")
    else:
        await safe_send(websocket, f"Unknown command: {command}")


async def handler(websocket):
    username = None
    try:
        username = (await websocket.recv()).strip()
        if not username:
            await websocket.close()
            return

        clients[websocket] = username
        print(f"{username} connected")
        await broadcast(f"{username} joined the chat")

        async for message in websocket:
            if message.startswith("/"):
                await handle_command(websocket, message)
            else:
                await broadcast(message)
    except websockets.ConnectionClosed:
        pass
    finally:
        if websocket in clients:
            del clients[websocket]
            print(f"{username} disconnected")
            await broadcast(f"{username} left the chat")


async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Server started on ws://localhost:8765")
        await asyncio.Future()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Server stopped")
