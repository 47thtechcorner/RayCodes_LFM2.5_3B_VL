import os
import sys
import time
import urllib.request
import subprocess

MODELS_DIR = "models"
MODEL_GGUF_NAME = "LFM2.5-VL-3B-Q4_0.gguf"
MMPROJ_GGUF_NAME = "mmproj-LFM2.5-VL-3B-F16.gguf"

MODEL_GGUF_URL = "https://huggingface.co/LiquidAI/LFM2.5-VL-3B-GGUF/resolve/main/LFM2.5-VL-3B-Q4_0.gguf"
MMPROJ_GGUF_URL = "https://huggingface.co/LiquidAI/LFM2.5-VL-3B-GGUF/resolve/main/mmproj-LFM2.5-VL-3B-F16.gguf"


def download_file(url: str, dest_path: str):
    """Downloads a file with streaming 64KB unbuffered chunk progress reporting."""
    if os.path.exists(dest_path) and os.path.getsize(dest_path) > 100000:
        size_mb = round(os.path.getsize(dest_path) / (1024 * 1024), 2)
        print(f"[OK] File already exists: {dest_path} ({size_mb} MB). Skipping download.")
        return

    print(f"[*] Downloading {url} -> {dest_path}...")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    
    start_time = time.time()
    with urllib.request.urlopen(req) as response:
        total_size = int(response.headers.get("content-length", 0))
        downloaded = 0
        chunk_size = 65536
        
        with open(dest_path, "wb", buffering=0) as f:
            while True:
                chunk = response.read(chunk_size)
                if not chunk:
                    break
                f.write(chunk)
                downloaded += len(chunk)
                
                if total_size > 0:
                    percent = (downloaded / total_size) * 100
                    downloaded_mb = downloaded / (1024 * 1024)
                    total_mb = total_size / (1024 * 1024)
                    sys.stdout.write(f"\r      Progress: {downloaded_mb:.1f} / {total_mb:.1f} MB ({percent:.1f}%)")
                    sys.stdout.flush()

    elapsed = round(time.time() - start_time, 2)
    final_mb = round(os.path.getsize(dest_path) / (1024 * 1024), 2)
    print(f"\n[OK] Downloaded {dest_path} ({final_mb} MB in {elapsed}s).")


def register_ollama(model_path: str, mmproj_path: str):
    """Registers the local GGUF model and vision adapter directly into Ollama via Modelfile."""
    model_abs = os.path.abspath(model_path).replace("\\", "/")
    mmproj_abs = os.path.abspath(mmproj_path).replace("\\", "/")
    
    modelfile_path = "Modelfile"
    modelfile_content = f'FROM "{model_abs}"\n'
    if os.path.exists(mmproj_path):
        modelfile_content += f'ADAPTER "{mmproj_abs}"\n'
        
    with open(modelfile_path, "w", encoding="utf-8") as f:
        f.write(modelfile_content)
        
    print(f"[*] Created Modelfile referencing model weights and vision adapter.")
    print("[*] Registering model in Ollama ('ollama create lfm2.5-vl-3b -f Modelfile')...")
    
    try:
        res = subprocess.run(["ollama", "create", "lfm2.5-vl-3b", "-f", modelfile_path], capture_output=True, text=True, timeout=120)
        if res.returncode == 0:
            print("[OK] Successfully registered model tag 'lfm2.5-vl-3b:latest' in local Ollama service!")
            return True
        else:
            print("STDERR:\n", res.stderr)
            return False
    except Exception as e:
        print("[!] Ollama registration note:", e)
        return False


def main():
    os.makedirs(MODELS_DIR, exist_ok=True)
    
    model_path = os.path.join(MODELS_DIR, MODEL_GGUF_NAME)
    mmproj_path = os.path.join(MODELS_DIR, MMPROJ_GGUF_NAME)
    
    print("=" * 60)
    print(" LFM2.5-VL-3B Downloader & Ollama Register")
    print("=" * 60)
    
    # 1. Download Model Weights
    download_file(MODEL_GGUF_URL, model_path)
    download_file(MMPROJ_GGUF_URL, mmproj_path)
    
    # 2. Register in Ollama
    print("\n[*] Registering downloaded GGUF weights into Ollama...")
    register_ollama(model_path, mmproj_path)
    
    print("\n[OK] Setup complete! You can now run 'python main.py'.")


if __name__ == "__main__":
    main()
