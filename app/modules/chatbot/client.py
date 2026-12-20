import httpx

from app.core.config import settings


CHATBOT_API_URL = settings.CHATBOT_API_URL
CHATBOT_API_TIMEOUT = 30.0


async def send_message(
    message: str,
    user_id: int,
) -> dict:

    payload = {
        "message": message,
        "user_id": user_id,
    }

    try:
        async with httpx.AsyncClient(
            timeout=CHATBOT_API_TIMEOUT
        ) as http_client:

            response = await http_client.post(
                f"{CHATBOT_API_URL}/chat",
                json=payload,
            )

            response.raise_for_status()

            return response.json()

    except httpx.TimeoutException:
        raise RuntimeError(
            "The chatbot API request timed out."
        )

    except httpx.ConnectError:
        raise RuntimeError(
            "Unable to connect to the chatbot API."
        )

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Chatbot API returned HTTP {exc.response.status_code}."
        )

    except httpx.RequestError as exc:
        raise RuntimeError(
            f"Chatbot API request failed: {exc}"
        )


async def check_health() -> dict:

    try:
        async with httpx.AsyncClient(
            timeout=10.0
        ) as http_client:

            response = await http_client.get(
                f"{CHATBOT_API_URL}/health"
            )

            response.raise_for_status()

            return response.json()

    except httpx.RequestError as exc:
        raise RuntimeError(
            f"Chatbot health check failed: {exc}"
        )

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Chatbot health endpoint returned HTTP "
            f"{exc.response.status_code}."
        )
