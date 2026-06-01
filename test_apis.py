import urllib.request
import json
import os

print("Checking local Ollama status...")
try:
    with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=3) as response:
        if response.status == 200:
            data = json.loads(response.read().decode('utf-8'))
            print("Ollama is running!")
            print("Available models:")
            for m in data.get('models', []):
                print(f"  - {m['name']}")
        else:
            print(f"Ollama returned status {response.status}")
except Exception as e:
    print("Ollama is not running locally (could not connect to http://localhost:11434):", e)

# Read key from KEY.txt
key_path = "KEY.txt"
if os.path.exists(key_path):
    with open(key_path, "r", encoding="utf-8") as f:
        openai_key = f.read().strip()
    print(f"\nRead OpenAI API key from {key_path} (length {len(openai_key)})")
    
    # Try calling OpenAI models list to verify if the key is valid
    print("Testing OpenAI API Key validity...")
    try:
        from openai import OpenAI
        client = OpenAI(api_key=openai_key)
        models = client.models.list()
        print("OpenAI API Key is VALID!")
        # Print a few models
        model_names = [m.id for m in models.data]
        print("Some available OpenAI models:", model_names[:5])
    except Exception as e:
        print("OpenAI API call failed with key from KEY.txt:", e)
else:
    print(f"\n{key_path} not found.")
