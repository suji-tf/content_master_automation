# auth_token.py
from utils.aws_util import get_aws_secret
# from config.global_config import global_config
import requests

SECRET_NAME = "sm/euw1/appe/df/pch/api/u"  # Replace with your actual secret name
REGION_NAME = "eu-west-1"

def get_token():
    secret = get_aws_secret(SECRET_NAME, REGION_NAME)
    # base_url = global_config['baseUrl']
    base_url = "https://api-uat.taylorfrancis.com/v2/auth/user/auth/token"  
    response = requests.post(base_url, data={
        'redirect_uri': secret['redirect_uri'],
        'client_id': secret['client_id'],
        'client_secret': secret['client_secret'],
        'grant_type': secret['grant_type'],
    })
    print("response :", response)
    return response.json()['id_token']
 