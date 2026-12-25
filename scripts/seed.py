import os
from pathlib import Path

import requests
from dotenv import load_dotenv

DOCS_DIR = Path(__file__).resolve().parent.parent / "sample_docs"


def parse_doc(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = lines[0].removeprefix("# ").strip()
    category = ""
    for line in lines:
        if line.startswith("Danh mục:"):
            category = line.removeprefix("Danh mục:").strip()
            break
    return {"title": title, "content": text, "category": category}


def main():
    load_dotenv()
    base_url = os.getenv("ASKDOCS_API_URL")
    if not base_url:
        print("Thiếu ASKDOCS_API_URL, hãy thêm vào file .env (xem .env.example)")
        return
    ok = 0
    files = sorted(DOCS_DIR.glob("*.md"))
    for path in files:
        doc = parse_doc(path)
        try:
            response = requests.post(f"{base_url}/documents", json=doc, timeout=5)
            response.raise_for_status()
        except requests.exceptions.ConnectionError:
            print("Không kết nối được server. Bạn đã chạy fastapi dev app/main.py chưa?")
            return
        except requests.exceptions.HTTPError as e:
            print(f"Lỗi {e.response.status_code} khi nạp {path.name}: {e.response.text}")
            continue
        created = response.json()
        print(f"Đã nạp id={created['id']}: {created['title']}")
        ok += 1
    print(f"Xong: nạp {ok}/{len(files)} tài liệu")


if __name__ == "__main__":
    main()