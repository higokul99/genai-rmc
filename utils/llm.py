# utils/llm.py

DEFAULT_LLM = "dummy"

def call_llm(prompt: str, model: str = DEFAULT_LLM) -> str:
    # Minimal dummy LLM simulation
    return f"[{model} response] {prompt}"
