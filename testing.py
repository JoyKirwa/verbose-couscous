from llama_cpp import Llama

# === Path to your quantized TinyLlama model ===
MODEL_PATH = "models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"

try:
    print("🔍 Loading model...")
    llm = Llama(
        model_path=MODEL_PATH,
        n_ctx=512,            # context window
        n_threads=4,          # adjust to your CPU
        n_gpu_layers=0,       # 0 = CPU only
        verbose=True
    )

    print("✅ Model loaded successfully!")

    # === Run a test prompt ===
    prompt = "Q: What is the capital of Kenya?\nA:"
    print("💬 Sending test prompt...")
    output = llm(prompt, max_tokens=50, stop=["\n", "</s>"])

    print("\n📤 Model Output:\n", output["choices"][0]["text"].strip())

except Exception as e:
    print("❌ Error loading or querying model:")
    print(e)
