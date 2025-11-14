import requests
from requests.auth import HTTPBasicAuth
from flask import current_app

def get_access_token():
    url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    response = requests.get(
        url, 
        auth=HTTPBasicAuth(current_app.config['CONSUMER_KEY'], current_app.config['CONSUMER_SECRET'])
    )
    return response.json().get('access_token')
