from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Smart Knowledge Assistant",
    description="Mini Enterprise RAG system",
    version="0.1.0"
)

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Smart Knowledge Assistant is running!"}

