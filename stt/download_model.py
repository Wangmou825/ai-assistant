#模型下载脚本
import os
import argparse
from huggingface_hub import snapshot_download

def download_whisper_model(model_name, save_path, proxy=None):
    """
    Download Whisper model from Hugging Face and save to specified path.
    """
    # Set proxy if provided
    if proxy:
        os.environ['HTTP_PROXY'] = proxy
        os.environ['HTTPS_PROXY'] = proxy

    # Ensure save path exists
    os.makedirs(save_path, exist_ok=True)

    # Download model
    print(f"Downloading {model_name} to {save_path}...")
    snapshot_download(
        repo_id=model_name,
        local_dir=save_path,
        local_dir_use_symlinks=False,
        cache_dir=save_path
    )
    print(f"Model {model_name} downloaded successfully to {save_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download Whisper model for STT")
    parser.add_argument("--model", default="openai/whisper-large-v3", help="Hugging Face model name")
    parser.add_argument("--save_path", default="/models/whisper-large-v3", help="Path to save the model")
    parser.add_argument("--proxy", default=None, help="Proxy for downloading (e.g., http://proxy:port)")
    args = parser.parse_args()

    download_whisper_model(args.model, args.save_path, args.proxy)
