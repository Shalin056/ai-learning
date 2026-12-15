import sys
import platform 

print("=== 1. Python ===")
print("Version: ", platform.python_version())

print("\n=== 2. Virtual environment ===")
in_venv = sys.prefix != sys.base_prefix
print("Inside the .venv?", in_venv) 

print("\n=== 3. Packages ===")
import ollama
import dotenv
print("ollama and python-dotenv are installed")

print("\n=== 4. Local LLM ===")
reply = ollama.chat(
    model = "llama3.2:3b",
    messages = [{"role": "user", "content": "Say hello to me in one short sentence."}],
)

print("The model says: ", reply.message.content)
