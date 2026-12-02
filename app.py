import os

import gradio as gr
import httpx

API = os.environ.get("IRA_API_URL", "").rstrip("/")
API_KEY = os.environ.get("IRA_API_KEY", "").strip()
TITLE = "IRA AI"


def _headers() -> dict[str, str]:
    if API_KEY:
        return {"X-Api-Key": API_KEY}
    return {}


def chat(message: str, history: list) -> str:
    if not API:
        return (
            "Backend not connected. In Space Settings → Variables, set "
            "IRA_API_URL to your public FastAPI base URL (no trailing slash), "
            'e.g. https://your-host.example.com. Optional: IRA_API_KEY if '
            "REQUIRE_API_KEY is enabled on the backend."
        )
    try:
        with httpx.Client(timeout=180.0) as client:
            r = client.post(
                f"{API}/api/chat",
                json={"message": message, "stream": False},
                headers=_headers(),
            )
            r.raise_for_status()
            data = r.json()
            msg = data.get("message") or {}
            return msg.get("content") or str(data)
    except httpx.HTTPStatusError as e:
        return f"API HTTP {e.response.status_code}: {e.response.text[:500]}"
    except Exception as e:
        return f"API error: {e}"


demo = gr.ChatInterface(
    chat,
    type="messages",
    title=TITLE,
    description=(
        "Gradio demo for IRA V1 (Prakrut Systems). Inference runs on your "
        "FastAPI + Ollama host—not inside this Space."
    ),
)

if __name__ == "__main__":
    demo.launch()