from fastapi import APIRouter, HTTPException, status

from support_agent.api.schemas import ChatRequest, ChatResponse
from support_agent.graph.workflow import run_workflow

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/ask", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        result = run_workflow(request.message, customer_id=request.customer_id)
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail="Chat workflow failed") from exc
    return ChatResponse(answer=result.get("answer", ""), intent=result.get("intent", "general"),
                        need_human=bool(result.get("need_human", False)),
                        sources=result.get("sources", []))
