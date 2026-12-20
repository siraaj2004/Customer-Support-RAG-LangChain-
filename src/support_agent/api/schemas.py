from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    customer_id: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    answer: str
    intent: str = "general"
    need_human: bool = False
    sources: list[str] = []


class UploadResponse(BaseModel):
    filename: str
    message: str
    success: bool = True
