from fastapi import FastAPI

app = FastAPI(
    title="Relavento CRM API",
    description="REST API for Relavento CRM",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}
