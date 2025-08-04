# src/chat_bot/app.py

import subprocess
import threading
import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Define the FastAPI app
app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/chat")
def chat(msg: str):
    return {"response": f"Echo: {msg}"}


def start_fastapi():
    uvicorn.run(app, host="0.0.0.0", port=8001)


def start_chainlit():
    subprocess.run(["chainlit", "run", "src/chat_bot/app.py", "--host", "0.0.0.0", "--port", "7860"])


if __name__ == "__main__":
    # Start FastAPI in a thread
    threading.Thread(target=start_fastapi).start()
    
    # Wait briefly to ensure FastAPI starts
    time.sleep(1)
    
    # Start Chainlit (blocks main thread)
    start_chainlit()
