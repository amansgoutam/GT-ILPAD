import sys
import os

print("Python version:", sys.version)

try:
    import torch
    print("PyTorch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("CUDA device name:", torch.cuda.get_device_name(0))
        print("CUDA device count:", torch.cuda.device_count())
except ImportError:
    print("PyTorch not installed.")

# Check for libraries
libs = ['transformers', 'openai', 'google.generativeai', 'groq', 'together', 'huggingface_hub', 'ollama', 'numpy', 'pandas', 'pyarrow']
print("\nLibrary checks:")
for lib in libs:
    try:
        __import__(lib)
        print(f"  {lib}: Installed")
    except ImportError:
        print(f"  {lib}: NOT Installed")

# Check environment variables
print("\nEnvironment Variables check:")
for var in ['OPENAI_API_KEY', 'GEMINI_API_KEY', 'GROQ_API_KEY', 'TOGETHER_API_KEY', 'HF_TOKEN']:
    val = os.environ.get(var)
    if val:
        print(f"  {var}: Set (length {len(val)})")
    else:
        print(f"  {var}: Not Set")
