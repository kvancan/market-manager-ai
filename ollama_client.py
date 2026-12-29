import json
from urllib.request import Request, urlopen
from urllib.error import URLError


def ask(question, context, model="qwen2.5:3b", base_url="http://127.0.0.1:11434"):
    messages = [
        {"role": "system", "content": "Türkçe yanıt veren market yönetimi asistanısın. Verilen stok ve satış bilgilerine dayan. İşlem yapmış gibi davranma."},
        {"role": "user", "content": f"Market verileri: {json.dumps(context, ensure_ascii=False)}\nSoru: {question}"},
    ]
    request = Request(base_url.rstrip("/") + "/api/chat",
                      data=json.dumps({"model": model, "messages": messages, "stream": False}).encode(),
                      headers={"Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=120) as response:
            return json.load(response)["message"]["content"]
    except (URLError, OSError, KeyError, ValueError) as exc:
        raise RuntimeError("Ollama yanıt vermedi. Servisi ve model adını kontrol edin.") from exc
