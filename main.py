import requests
MODEL = "phi3:mini"

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "tinyllama"   # FAST model


def generate_ai_insights(summary):
    try:
        response = requests.post(
    OLLAMA_URL,
    json={
        "model": MODEL,
        "prompt": f"""
You MUST follow instructions strictly.

Return ONLY this exact structure:

Key Insights:
- short point
- short point

Problems / Risks:
- short point
- short point

Action Suggestions:
- short point
- short point

STRICT RULES:
- Do NOT add 'Analysis'
- Do NOT add 'Rule'
- Do NOT explain anything
- Do NOT add extra sections
- Do NOT use numbering
- ONLY use '-' bullet points

If you break the format, the answer is WRONG.

Data:
{summary}
""",
        "stream": False
    },
    timeout=120
)
        data = response.json()

        return data.get("response", "No response from model.")

    except requests.exceptions.ConnectionError:
        return "❌ Ollama is not running. Run: ollama run tinyllama"

    except requests.exceptions.Timeout:
        return "⏳ Model is slow. Try again."

    except Exception as e:
        return f"❌ Error: {e}"