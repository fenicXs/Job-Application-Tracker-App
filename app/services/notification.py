import httpx
from app.config import settings


def send_notification(event_type: str, data: dict):
    if not settings.N8N_WEBHOOK_URL:
        return

    try:
        response = httpx.post(
            url=settings.N8N_WEBHOOK_URL,
            json={"event_type": event_type, "data": data}
        )
        response.raise_for_status()
    except httpx.HTTPError as e:
        print(f"Error sending notification: {e}")

def send_resume_notification(data: dict):
    if not settings.RESUME_WEBHOOK_URL:
        return

    try:
        response = httpx.post(
            url=settings.RESUME_WEBHOOK_URL,
            json=data
        )
        response.raise_for_status()
    except httpx.HTTPError as e:
        print(f"Error sending resume notification: {e}")