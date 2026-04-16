# ovos-jarvis-plugin

`ovos-jarvis-plugin` is an OVOS persona solver plugin that forwards utterances to a Jarvis AI agent exposed through an n8n webhook.

## What it does

- Receives user utterances from OVOS persona mode
- Sends them to an n8n webhook via HTTP POST
- Returns the webhook response back to OVOS as spoken output

By default it targets:

`http://127.0.0.1:5677/webhook/3eb829d2-c64c-479e-a0e2-ed6f7d1aa052`

## Install

```bash
pip install git+https://github.com/MenneBos/ovos-jarvis-plugin.git
```

## Persona configuration

Create `~/.config/ovos_persona/jarvis.json`:

```json
{
  "name": "Jarvis",
  "solvers": [
    "ovos-solver-jarvis-plugin"
  ],
  "ovos-solver-jarvis-plugin": {
    "webhook_url": "http://127.0.0.1:5677/webhook/3eb829d2-c64c-479e-a0e2-ed6f7d1aa052",
    "timeout": 10
  }
}
```

### n8n webhook note

- `/webhook-test/` is meant for n8n workflow testing
- `/webhook/` is the production endpoint used when your workflow is active

## Activate persona

Say:

**"Chat with Jarvis"**

## Docker networking tip

If OVOS and n8n run in separate containers, `127.0.0.1` in OVOS points to the OVOS container itself. Use the host IP or reachable container hostname in `webhook_url` instead.

## Direct Python usage

```python
from ovos_jarvis_plugin import JarvisWebhookSolver

solver = JarvisWebhookSolver({
    "webhook_url": "http://127.0.0.1:5677/webhook/3eb829d2-c64c-479e-a0e2-ed6f7d1aa052",
    "timeout": 10,
})

answer = solver.get_spoken_answer("Hello Jarvis", lang="en-us")
print(answer)
```
