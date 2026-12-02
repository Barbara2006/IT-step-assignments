import asyncio
import websockets
from websockets.exceptions import ConnectionClosed


async def receive_messages(websocket):
    try:
        async for message in websocket:
            print(f"\r{message}\n> ", end="", flush=True)
    except ConnectionClosed:
        pass
    print("\rDisconnected from server. Press Enter to quit.")


async def main():
    username = ""
    while not username:
        username = input("Enter your username: ").strip()

    try:
        websocket = await websockets.connect("ws://localhost:8765")
    except OSError:
        print("Could not connect to the server.")
        return

    async with websocket:
        await websocket.send(username)
        print(f"Connected as {username}. Commands: /echo <text>, /users, exit")
        receive_task = asyncio.create_task(receive_messages(websocket))
        try:
            while True:
                text = await asyncio.to_thread(input, "> ")
                text = text.strip()
                if receive_task.done():
                    break
                if not text:
                    continue
                if text.lower() == "exit":
                    break
                if text.startswith("/"):
                    await websocket.send(text)
                else:
                    await websocket.send(f"[{username}]: {text}")
        except (ConnectionClosed, EOFError, KeyboardInterrupt):
            pass
        finally:
            receive_task.cancel()
            try:
                await receive_task
            except asyncio.CancelledError:
                pass
    print("You left the chat.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
