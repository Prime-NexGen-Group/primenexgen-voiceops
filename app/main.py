from fastapi import FastAPI

app = FastAPI(title="PrimeNexGen VoiceOps")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "primenexgen-voiceops"}
