from fastapi import APIRouter, Depends
from app.core.dependencies import get_current_active_user

from app.modules.users.models import User
from app.modules.chatbot import service
from app.modules.chatbot.schemas import ChatRequest, ChatResponse

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])


@router.post("/message", response_model=ChatResponse)
async def send_message(
    data: ChatRequest,
    current_user: User = Depends(get_current_active_user),
):
    response = await service.get_chatbot_response(
        message=data.message,
        user_id=current_user.id,
    )

    return ChatResponse(response=response)


@router.get("/health")
async def chatbot_health(
    current_user: User = Depends(get_current_active_user),
):
    return await service.check_chatbot_health()
