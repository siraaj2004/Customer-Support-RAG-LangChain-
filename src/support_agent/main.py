from fastapi import FastAPI

from support_agent.api.routes_chat import router as chat_router
from support_agent.api.routes_upload import router as upload_router

app = FastAPI(title="Customer Support Agent API", version="1.0.0")
app.include_router(chat_router)
app.include_router(upload_router)


@app.get("/")
def home():
    return {"message": "Welcome to the Customer Support Agent API!"}


@app.get("/health")
def health():
    return {"status": "healthy"}
