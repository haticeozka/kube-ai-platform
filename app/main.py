from fastapi import FastAPI

app = FastAPI(
    title="Kube AI Platform",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "kube-ai-platform",
        "version": "0.1.0"
    }

@app.get("/health")
def health():
    return {
        "healthy": True
    }
