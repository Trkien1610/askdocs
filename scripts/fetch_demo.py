import os
import requests
from dotenv import load_dotenv
def main():
    load_dotenv()
    base_url= os.getenv("DEMO_API_URL")
    if not base_url:
        print("Đường dẫn không tồn tại")
        return 
    url= f"{base_url}/posts/1"
    try :
        response= requests.get(url, timeout=5)
        response.raise_for_status()
        data= response.json()
        print(data['title'])
        print(data['body'])    
    except requests.exceptions.HTTPError as e:
        print(f"Lỗi {e.response.status_code}")
    except requests.exceptions.ConnectionError:
        print("Lỗi không kết nối được")
    except requests.exceptions.Timeout:
        print("Quá thời gian đợi")
if __name__ == "__main__":
    main()  