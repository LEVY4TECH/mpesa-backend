import base64
from datetime import datetime
import requests
from flask import current_app, Blueprint, request, jsonify
from .access_token import get_access_token

stk_bp = Blueprint('stk', __name__)

@stk_bp.route("/stkpush", methods=["POST"])
def stk_push():
    data = request.json
    phone = data.get("phone")
    amount = data.get("amount")

    access_token = get_access_token()
    shortcode = current_app.config['SHORTCODE']
    passkey = current_app.config['PASSKEY']
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    password = base64.b64encode((shortcode + passkey + timestamp).encode()).decode()

    payload = {
        "BusinessShortCode": shortcode,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone,
        "PartyB": shortcode,
        "PhoneNumber": phone,
        "CallBackURL": current_app.config['CALLBACK_URL'],
        "AccountReference": "Test",
        "TransactionDesc": "Payment"
    }

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest",
        json=payload,
        headers=headers
    )

    return jsonify(response.json())
