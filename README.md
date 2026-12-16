# askdocs
Askdocs là trợ lí trả lời câu hỏi dựa trên nội quy và tài liệu nội bộ 

Dự án này cho người trong nội bộ hoặc người quản trị dùng để tra cứu

## Cài đặt
### Đưa code về
```
cd Desktop
git clone https://github.com/Trkien1610/askdocs.git
cd askdocs
code .
```

### tạo .venv
```
python -m venv .venv  
```

### bật .venv(trong powershell)
```
.venv\Scripts\activate.ps1
```

### Cài đặt thư viện
```
pip install -r requirements.txt
```

### Tạo file mới .env copy từ .env.example
```
copy .env.example .env
```

### Chạy thử file fetch_demo.py
```
python scripts/fetch_demo.py
```