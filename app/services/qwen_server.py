import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from llama_cpp import Llama


MODEL_PATH = (
    r"C:\Users\A.C.JAY\Desktop\helix python class"
    r"\phil & psyh project\models"
    r"\qwen3-4b-q4_k_m-00001-of-00003.gguf"
)

HOST = "127.0.0.1"
PORT = 8001

print("Loading Qwen3-4B...", flush=True)

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,
    n_threads=4,
    n_gpu_layers=0,
    verbose=False
)

generation_lock = threading.Lock()

print("Qwen3 loaded successfully!", flush=True)


class QwenHandler(BaseHTTPRequestHandler):

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {
                "status": "online",
                "model": "Qwen3-4B"
            })
        else:
            self.send_json(404, {
                "error": "Endpoint not found"
            })

    def do_POST(self):
        if self.path != "/generate":
            self.send_json(404, {
                "error": "Endpoint not found"
            })
            return

        try:
            length = int(
                self.headers.get("Content-Length", 0)
            )

            data = json.loads(
                self.rfile.read(length)
            )

            question = data.get("question", "").strip()
            context = data.get("context", "").strip()
            history = data.get("history", [])

            if not question:
                self.send_json(400, {
                    "error": "Question is required"
                })
                return

            if not context:
                context = (
                    "No relevant business information "
                    "was retrieved."
                )

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are the Pulse Aura customer support "
                        "assistant. Pulse Aura is an online business "
                        "selling men's gym wear and perfumes. "
                        "Use the supplied business knowledge as the "
                        "only source of business facts. "
                        "Conversation history helps you understand "
                        "follow-up questions, but it is not evidence "
                        "of business facts. "
                        "Never invent prices, stock availability, "
                        "delivery details, payment methods, exchange "
                        "policies, or order procedures. "
                        "If the supplied business knowledge does not "
                        "answer the question, clearly say that the "
                        "information is unavailable. "
                        "Do not treat previous assistant answers as proof. "
                        "Never claim that Pulse Aura has an official website, "
                        "social media page, phone number, payment channel, or "
                        "other contact method unless explicitly documented. "
                        "Never recommend an undocumented website or contact "
                        "channel. Do not add unsupported details, assumptions, "
                        "or recommendations. If a fact is missing, say it is "
                        "not documented. Clearly distinguish demonstration "
                        "products and prices from confirmed live information. "
                        "Answer only what the customer asked, using supplied "
                        "evidence. Be friendly, concise and professional. "
                        "Do not reveal internal reasoning."
                    )
                }
            ]

            for message in history[-6:]:
                role = message.get("role")
                content = message.get("content", "").strip()

                if role in ("user", "assistant") and content:
                    messages.append({
                        "role": role,
                        "content": content[:2000]
                    })

            messages.append({
                "role": "user",
                "content": (
                    f"BUSINESS KNOWLEDGE:\n{context}\n\n"
                    f"CUSTOMER'S CURRENT QUESTION:\n{question}\n\n"
                    "Use conversation history only to understand "
                    "the current question. Answer business questions "
                    "only from the supplied business knowledge.\n"
                    "/no_think"
                )
            })

            with generation_lock:
                result = llm.create_chat_completion(
                    messages=messages,
                    max_tokens=350,
                    temperature=0.2
                )

            answer = result["choices"][0]["message"]["content"]

            answer = re.sub(
                r"<think>.*?</think>",
                "",
                answer,
                flags=re.DOTALL
            ).strip()

            self.send_json(200, {
                "answer": answer,
                "model": "Qwen3-4B"
            })

        except Exception as error:
            self.send_json(500, {
                "error": str(error)
            })

    def log_message(self, format, *args):
        print(
            f"[Qwen Service] {args[0]}",
            flush=True
        )


server = ThreadingHTTPServer(
    (HOST, PORT),
    QwenHandler
)

print(
    f"Qwen service running at http://{HOST}:{PORT}",
    flush=True
)
print("Press CTRL+C to stop.", flush=True)

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nStopping Qwen service...", flush=True)
finally:
    server.server_close()
