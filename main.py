from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import edge_tts, io

app = FastAPI()

@app.get("/tts")
async def tts(text: str, voice: str = "en-US-EmmaNeural"):
    communicate = edge_tts.Communicate(text, voice)
    audio = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio.write(chunk["data"])
    audio.seek(0)
    return StreamingResponse(audio, media_type="audio/mpeg")
