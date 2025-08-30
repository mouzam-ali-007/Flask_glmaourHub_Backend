import json, os, sys, time
from pathlib import Path
from dotenv import load_dotenv
import requests

load_dotenv()

PROVIDER = os.getenv("PROVIDER", "ollama").lower()
MEM_PATH = Path("memory.json")
SYSTEM_PROMPT = (
    "You are a helpful, concise assistant. "
    "Be practical, avoid fluff, and use simple wording."
)

def load_memory():
    if MEM_PATH.exists():
        return json.loads(MEM_PATH.read_text(encoding="utf-8"))
    return {"messages": [{"role": "system", "content": SYSTEM_PROMPT}]}

def save_memory(mem):
    MEM_PATH.write_text(json.dumps(mem, ensure_ascii=False, indent=2), encoding="utf-8")

def chat_ollama(messages):
    url = os.getenv("OLLAMA_URL", "http://localhost:11434") + "/api/chat"
    model = os.getenv("OLLAMA_MODEL", "llama3.1")
    resp = requests.post(url, json={"model": model, "messages": messages, "stream": False}, timeout=120)
    resp.raise_for_status()
    return resp.json()["message"]["content"]

def chat_openai(messages):
    try:
        from openai import OpenAI
    except Exception as e:
        raise RuntimeError("Install openai: pip install openai>=1.40") from e
    client = OpenAI()
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    resp = client.chat.completions.create(model=model, messages=messages)
    return resp.choices[0].message.content

def reply(messages):
    if PROVIDER == "openai":
        return chat_openai(messages)
    return chat_ollama(messages)

def main():
    print("🤖 Python Chatbot — type 'reset' to clear memory, 'exit' to quit.")
    memory = load_memory()

    while True:
        try:
            user = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break

        if user.lower() in {"exit", "quit"}:
            print("Bye!")
            break
        if user.lower() == "reset":
            memory = {"messages": [{"role": "system", "content": SYSTEM_PROMPT}]}
            save_memory(memory)
            print("Memory reset.")
            continue

        memory["messages"].append({"role": "user", "content": user})
        try:
            t0 = time.time()
            content = reply(memory["messages"])
            dt = time.time() - t0
        except Exception as e:
            print(f"Error: {e}")
            continue

        memory["messages"].append({"role": "assistant", "content": content})
        # Keep memory short (last 10 user/assistant turns + system)
        trimmed = [memory["messages"][0]] + memory["messages"][-20:]
        memory["messages"] = trimmed
        save_memory(memory)

        print(f"\nBot ({dt:.1f}s): {content}")

if __name__ == "__main__":
    main()
