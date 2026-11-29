from llama_cpp import Llama

MODEL_PATH = (
    r"C:\Users\A.C.JAY\Desktop\helix python class"
    r"\phil & psyh project\models"
    r"\qwen3-4b-q4_k_m-00001-of-00003.gguf"
)

print("Loading Qwen3-4B...")

llm = Llama(
    model_path=MODEL_PATH,
    n_ctx=4096,
    n_threads=4,
    n_gpu_layers=0,
    verbose=False
)

print("Model loaded successfully!")

response = llm.create_chat_completion(
    messages=[
        {
            "role": "system",
            "content": (
                "You are Pulse Aura's customer support assistant. "
                "Pulse Aura sells men's gym wear and perfumes online. "
                "Give concise, friendly, professional answers. "
                "Never reveal internal reasoning."
            )
        },
        {
            "role": "user",
            "content": (
                "What can you help a Pulse Aura customer with? "
                "/no_think"
            )
        }
    ],
    max_tokens=300,
    temperature=0.3
)

answer = response["choices"][0]["message"]["content"]

print("\n=== CUSTOMER-FACING RESPONSE ===\n")
print(answer)
