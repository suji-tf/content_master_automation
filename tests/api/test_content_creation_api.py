import pytest
import requests


# from config.global_config import global_config
# from tests.auth_token import get_token

@pytest.mark.asyncio
def test_get_product_by_isbn_large_response():
    isbn = 9789815129724
    # token = get_token()
    token = ""
    api_url = f"https://api-uat.taylorfrancis.com/v4/products?identifierName=isbn&identifierValues={isbn}&apiVersion=4.0.1&responseGroup=large"
    print('API URL:', api_url)
    headers = {
        'Authorization': f'idtoken {token}',
    }
    response = requests.get(api_url, headers=headers)
    print('Response :', response)
    print('Response code :', response.status_code)
    # assert response.ok
    data = response.json()
    print('Response Data:', data)
    # assert 'id' in data