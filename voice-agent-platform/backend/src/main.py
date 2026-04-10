from fastapi import FastAPI

app = FastAPI(
    title="AptixVoice API",
    description="Backend API for the AptixVoice Platform",
    version="0.1.0"
)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "AptixVoice Backend"}