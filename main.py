from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from dotenv import load_dotenv
import datetime
import uvicorn
import os

load_dotenv()

g_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options={
        'api_version': 'v1'
    }
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def read_root():
    return {"message": "This is the backend for WizHire"}


@app.post("/token")
async def generate_token():

    now = datetime.datetime.now(tz=datetime.timezone.utc)

    token = g_client.auth_tokens.create(
        config={
            'uses': 1,  # The ephemeral token can only be used to start a single session
            # Default is 30 minutes in the future
            'expire_time': now + datetime.timedelta(minutes=30),
            # 'expire_time': '2025-05-17T00:00:00Z',   # Accepts isoformat.
            # Default 1 minute in the future
            'new_session_expire_time': now + datetime.timedelta(minutes=1),
            'http_options': {'api_version': 'v1alpha'},
        }
    )

    return {
        'message': 'Token generated successfully',
        'token': token
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
