
from app.modules.chatbot import client


async def send_message(
    message: str,
    user_id: int,
) -> dict:

    if not message or not message.strip():
        raise ValueError("Message cannot be empty.")

    response = await client.send_message(
        message=message.strip(),
        user_id=user_id,
    )

    return response


async def get_chatbot_response(
    message: str,
    user_id: int,
) -> str:

    response = await send_message(
        message=message,
        user_id=user_id,
    )

    answer = response.get("response")

    if not answer:
        raise ValueError("Chatbot returned an empty response.")

    return answer


async def check_chatbot_health() -> dict:

    return await client.check_health()
