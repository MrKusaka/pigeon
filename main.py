from aiohttp import ClientSession
from fastapi import FastAPI, HTTPException
import os
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title='Pigeon')

MATTERMOST_API_URL = os.getenv("MATTERMOST_API_URL")
MATTERMOST_BEARER_TOKEN = os.getenv("MATTERMOST_BEARER_TOKEN")
MATTERMOST_CHANNEL_ID = os.getenv("MATTERMOST_CHANNEL_ID")



class Message(BaseModel):
    text: str

@app.post("/send_message/")
async def send_message(message: Message):
    payload = {
        "channel_id": MATTERMOST_CHANNEL_ID,
        "message": message.text
    }

    headers = {
        "Authorization": f"Bearer {MATTERMOST_BEARER_TOKEN}",
        "Content-Type": "application/json"
    }

    async with ClientSession() as session:
        async with session.post(f"{MATTERMOST_API_URL}/api/v4/posts", json=payload, headers=headers) as response:
            if response.status != 201:
                raise HTTPException(status_code=response.status, detail=f"Ошибка {response.status} при отправке сообщения")
            return {"status": "success", "message": "сообщение отправлено в канал"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)