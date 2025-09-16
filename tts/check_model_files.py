import os
from huggingface_hub import list_repo_files

def check_model(local_path, repo_id="openai/whisper-large-v3"):
    """
    检查本地模型文件是否完整。
    """
    print(f"📂 检查本地目录: {local_path}")
    if not os.path.exists(local_path):
        print("❌ 本地目录不存在！")
        return
    
    # 获取本地文件
    local_files = []
    for root, _, files in os.walk(local_path):
        for f in files:
            rel_path = os.path.relpath(os.path.join(root, f), local_path)
            local_files.append(rel_path)
    local_files = set(local_files)

    # 从 Hugging Face 获取远程文件列表
    print(f"🌍 从 Hugging Face 获取 {repo_id} 文件列表...")
    repo_files = set(list_repo_files(repo_id))

    # 对比
    missing_files = repo_files - local_files
    extra_files = local_files - repo_files

    print("\n=== 检测结果 ===")
    if missing_files:
        print("⚠️ 缺少以下文件：")
        for f in sorted(missing_files):
            print(f"  - {f}")
    else:
        print("✅ 没有缺失文件")

    if extra_files:
        print("\nℹ️ 本地多出的文件（不影响使用）：")
        for f in sorted(extra_files):
            print(f"  - {f}")
    else:
        print("✅ 没有多余文件")

if __name__ == "__main__":
    local_model_path = os.path.expanduser("~/my-project/ai-assistant/config/models/whisper-large-v3")
    check_model(local_model_path)
