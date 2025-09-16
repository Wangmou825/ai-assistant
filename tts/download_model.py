import os
import argparse
from huggingface_hub import snapshot_download

def download_tts_model(model_name, save_path, proxy=None):
    """
    Download TTS model from Hugging Face and save to specified path.
    """
    if proxy:
        os.environ['HTTP_PROXY'] = proxy
        os.environ['HTTPS_PROXY'] = proxy

    os.makedirs(save_path, exist_ok=True)

    print(f"Downloading {model_name} to {save_path}...")
    snapshot_download(
        repo_id=model_name,
        local_dir=save_path,
        local_dir_use_symlinks=False,
        cache_dir=save_path
    )
    print(f"Model {model_name} downloaded successfully to {save_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download TTS model")
    parser.add_argument("--model", default="myshell-ai/MeloTTS-Chinese", help="Hugging Face model name")
    parser.add_argument("--save_path", default="../config/models/melo-tts-chinese", help="Path to save the model")
    parser.add_argument("--proxy", default=None, help="Proxy for downloading (e.g., http://192.168.31.183:7897)")
    args = parser.parse_args()

    download_tts_model(args.model, args.save_path, args.proxy)
