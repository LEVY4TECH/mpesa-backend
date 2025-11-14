from flask import Blueprint, request, jsonify
from database.db import get_db_connection

callback_bp = Blueprint('callback', __name__)

@callback_bp.route("/callback", methods=["POST"])
def mpesa_callback():
    data = request.json
    print("STK Callback Received:", data)

    # Save to DB
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO payments (phone, amount, result)
            VALUES (%s, %s, %s)
        """, (
            data.get('Body', {}).get('stkCallback', {}).get('CallbackMetadata', {}).get('Item', [{}])[0].get('Value', None),
            data.get('Body', {}).get('stkCallback', {}).get('CallbackMetadata', {}).get('Item', [{}])[1].get('Value', None),
            str(data)
        ))
        conn.commit()
    except Exception as e:
        print("DB Insert Error:", e)
    finally:
        cur.close()
        conn.close()

    return jsonify({"ResultCode": 0, "ResultDesc": "Accepted"})
