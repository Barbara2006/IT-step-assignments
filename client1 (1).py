import asyncio
import contextlib

import websockets


async def receive_messages(websocket):
    try:
        async for message in websocket:
            print(message)
    except websockets.ConnectionClosed:
        pass
    print("Disconnected from server")


async def main():
    username = ""
    while not username:
        username = (await asyncio.to_thread(input, "Enter your username: ")).strip()

    try:
        async with websockets.connect("ws://localhost:8765") as websocket:
            await websocket.send(username)
            receive_task = asyncio.create_task(receive_messages(websocket))

            try:
                while not receive_task.done():
                    text = await asyncio.to_thread(input, "")
                    text = text.strip()

                    if text.lower() == "exit":
                        break
                    if not text:
                        continue

                    if text.startswith("/"):
                        await websocket.send(text)
                    else:
                        await websocket.send(f"[{username}]: {text}")
            except websockets.ConnectionClosed:
                pass
            finally:
                receive_task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                    await receive_task
    except OSError:
        print("Could not connect to the server")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        pass
