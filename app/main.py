from fastapi import FastAPI

from app.api.routes import router


app = FastAPI(
    title="Tech Support Chatbot",
    version="1.0.0",
    description="ML-powered technical support assistant."
)


app.include_router(router)