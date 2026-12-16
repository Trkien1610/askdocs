import os
import requests
from dotenv import load_dotenv
def main():
    load_dotenv()
    base_url = os.getenv("DEMO_API_URL")
    if not base_url:
        print("Thiếu cầu hình, cần tạo file .env copy từ .env.example ")
        return 
    url= f"{base_url}/posts/1"
    try :
        response = requests.get(url, timeout=5)
        response.raise_for_status()     
        data = response.json()
        print(data['title'])
        print(data['body'])    
    except requests.exceptions.HTTPError as e:
        print(f" Server trả về lỗi {e.response.status_code}")
    except requests.exceptions.ConnectionError:
        print("kiểm tra mạng hoặc DEMO_API_URL trong .env")
    except requests.exceptions.Timeout:
        print("Quá thời gian đợi")
if __name__ == "__main__":
    main()  