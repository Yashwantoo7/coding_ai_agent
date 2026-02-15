import os

WORKSPACE_DIR = "workspace"

def write_file(filename: str, content: str):
    path = os.path.join(WORKSPACE_DIR, filename)

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"[FILE WRITTEN] {filename}")
