import asyncio
import websockets
from websockets.exceptions import ConnectionClosed

clients = {}


async def send_safe(websocket, message):
    try:
        await websocket.send(message)
    except ConnectionClosed:
        pass


async def broadcast(message, exclude=None):
    for websocket in list(clients):
        if websocket is not exclude:
            await send_safe(websocket, message)


async def handle_command(websocket, message):
    if message == "/echo" or message.startswith("/echo "):
        text = message[len("/echo"):].strip()
        await send_safe(websocket, f"[Echo]: {text.upper()}")
    elif message == "/users":
        users = ", ".join(clients.values())
        await send_safe(websocket, f"[Server]: Online users ({len(clients)}): {users}")
    else:
        await send_safe(websocket, "[Server]: Unknown command. Available commands: /echo <text>, /users")


async def handler(websocket):
    try:
        username = (await websocket.recv()).strip()
    except ConnectionClosed:
        return
    if not username:
        username = "Anonymous"
    clients[websocket] = username
    print(f"{username} connected")
    await broadcast(f"{username} joined the chat", exclude=websocket)
    try:
        async for message in websocket:
            if message.startswith("/"):
                await handle_command(websocket, message)
            else:
                await broadcast(message)
    except ConnectionClosed:
        pass
    finally:
        clients.pop(websocket, None)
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
