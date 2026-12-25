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

Kết quả mong đợi 

```
sunt aut facere repellat provident occaecati excepturi optio reprehenderit
quia et suscipit
suscipit recusandae consequuntur expedita et cum
reprehenderit molestiae ut ut quas totam
nostrum rerum est autem sunt rem eveniet architecto
```
### Chạy thử server
```
fastapi dev app/main.py  
```
### Nạp dữ liệu mẫu ( cần chạy server trước )
```
python scripts/seed.py
```
