import chainlit as cl
import httpx
import asyncio
import uvicorn

from fastapi import FastAPI
from main import app as fastapi_app

API_URL = "http://localhost:8001/chat"

# Chainlit message handler
@cl.on_message
async def handle_message(message: cl.Message):
    async with httpx.AsyncClient() as client:
        response = await client.get(API_URL, params={"msg": message.content})
        data = response.json()
        await cl.Message(content=data["response"]).send()

# Concurrent runner
async def main():
    # Run FastAPI on 8001
    config = uvicorn.Config(fastapi_app, host="0.0.0.0", port=8001)
    server = uvicorn.Server(config)

    # Run both Chainlit and FastAPI concurrently
    await asyncio.gather(
        cl.run_async(port=7860),  # Chainlit
        server.serve()
    )

if __name__ == "__main__":
    asyncio.run(main())