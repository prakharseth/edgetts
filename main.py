from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import edge_tts, io

app = FastAPI()

# This is the new section that fixes the "Failed to fetch" error
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows any website to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/tts")
async def tts(text: str, voice: str = "en-US-EmmaNeural"):
    communicate = edge_tts.Communicate(text, voice)
    audio = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio.write(chunk["data"])
    audio.seek(0)
    return StreamingResponse(audio, media_type="audio/mpeg")
