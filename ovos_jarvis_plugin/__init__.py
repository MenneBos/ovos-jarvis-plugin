import uuid
import requests

from ovos_plugin_manager.templates.solvers import QuestionSolver
from ovos_utils.log import LOG

DEFAULT_WEBHOOK_URL = "http://127.0.0.1:5677/webhook/Jarvis_n8n"
DEFAULT_TIMEOUT = 10


class JarvisWebhookSolver(QuestionSolver):
    def __init__(self, config=None, *args, **kwargs):
        config = config or {}
        super().__init__(config, *args, **kwargs)
        self.webhook_url = config.get("webhook_url", DEFAULT_WEBHOOK_URL)
        self.timeout = config.get("timeout", DEFAULT_TIMEOUT)

    def get_spoken_answer(self, query, lang=None, units=None):
        session_id = str(uuid.uuid4())
        payload = {
            "message": query,
            "session_id": session_id,
        }
        try:
            response = requests.post(
                self.webhook_url,
                json=payload,
                timeout=self.timeout,
            )
            response.raise_for_status()
        except requests.RequestException as e:
            LOG.error(f"Jarvis webhook request failed: {e}")
            return None

        try:
            data = response.json()
        except ValueError:
            text = response.text.strip()
            return text or None

        if isinstance(data, dict):
            for key in ("output", "text", "response", "answer", "message"):
                value = data.get(key)
                if isinstance(value, str) and value.strip():
                    return value.strip()
                if value is not None:
                    return str(value)
        elif isinstance(data, str) and data.strip():
            return data.strip()

        return None


JARVIS_PERSONA = {
    "name": "Jarvis",
    "solvers": [
        "ovos-solver-jarvis-plugin"
    ],
    "ovos-solver-jarvis-plugin": {
        "webhook_url": DEFAULT_WEBHOOK_URL
    }
}