# test_get_product_api.py
import pytest
import requests
# from config.global_config import global_config
from api_clients.auth_client import get_token

@pytest.mark.asyncio
def test_get_product_by_isbn_large_response():
    isbn = 9789815129724
    token = get_token()
    # token = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJpcCI6IiIsInNjb3BlIjpbInByb2R1Y3RfYWNjZXNzIl0sInRlcnJpdG9yeV90eXBlIjoiY291bnRyeSIsImNsaWVudCI6eyJfaWQiOiI1YmNkNzQxMjg0ZDJjZjFmMDBjOTI3NmUiLCJ1c2VybmFtZSI6InJhamVzaC5rdXNod2FoYS5nYjFAaW5mb3JtYS5jb20iLCJuYW1lIjoiVU5TREciLCJjbGllbnRJZCI6IjhjMDYxOWVhN2U3ZGM2ODE5YjdlYzY1MTliYTZjOTc0MDVhMDQyZjRkMTM4Mzc1ZDQ1MDgxNDUxYzk5MDU4MTAiLCJyZWRpcmVjdF91cmlzIjpbImh0dHA6Ly9sb2NhbGhvc3Q6ODA4MCJdfSwiciI6WyJCVVMiXSwiaXNzIjoiaHR0cHM6Ly9hY2NvdW50cy11YXQudGF5bG9yZnJhbmNpcy5jb20vaWRlbnRpdHkvIiwiZXhwIjoxNzU2OTcxNTI5LCJpYXQiOjE3NTY5Njc5MjksImF1ZCI6IjhjMDYxOWVhN2U3ZGM2ODE5YjdlYzY1MTliYTZjOTc0MDVhMDQyZjRkMTM4Mzc1ZDQ1MDgxNDUxYzk5MDU4MTAiLCJzdWIiOm51bGx9.RPh4kB1i4ZVngm-80oMpRYVel2vV82JhnmF7OggCHiUIWcZzHvV2rjMS90gxr_nSUKiUpFtgNLABqzl9Fz3cBoOJLbt5rpKz89cmoK_J0IHTVxuFbUt-FUTgVhZb55pPCUbDJ_ctMrPj8nlsOIaTrTgI2sjJ5lK4lac60klMeA2EbZljsKhuk7sZhODWmXBeSt6Q5jzrAgOu5SaSNMoxQFXYqd-bcG2FYOYGjhZwXh49uXTEZIbOX6g732gyMdwZwJ5uHoznbh9FB7BtxdbQeEfX0lJWGh-1pWk0rnA4z2aXH1tJ9LV6YAzWWwJ1tjbciMV1lK2cjrHdY6vykVe-Rw"
    api_url = f"https://api-uat.taylorfrancis.com/v4/products?identifierName=isbn&identifierValues={isbn}&apiVersion=4.0.1&responseGroup=large"
    print('API URL:', api_url)
    headers = {
        'Authorization': f'idtoken {token}',
    }
    response = requests.get(api_url, headers=headers)
    print('Response :', response)
    print('Response code :', response.status_code)
    # assert response.ok
    # data = response.json()
    # print('Response Data:', data)
    # assert 'id' in data
