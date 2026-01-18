
try:
    print("Importing torch...")
    import torch
    print(f"Torch version: {torch.__version__}")
    
    print("Importing transformers...")
    import transformers
    from transformers import pipeline
    print(f"Transformers version: {transformers.__version__}")
    
    print("Checking CUDA availability (should be False for CPU-only, but libraries might be present)...")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    print("Testing model load (TinyLlama)...")
    model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    pipe = pipeline("text-generation", model=model_id, torch_dtype=torch.float32, device_map="cpu")
    
    print("Model loaded successfully!")
    
    print("Testing generation...")
    messages = [{"role": "user", "content": "Hi!"}]
    prompt = pipe.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    out = pipe(prompt, max_new_tokens=10)
    print("Output:", out[0]["generated_text"])
    
    print("VERIFICATION SUCCESSFUL")

except Exception as e:
    print(f"VERIFICATION FAILED: {e}")
    exit(1)
