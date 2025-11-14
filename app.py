from flask import Flask
from dotenv import load_dotenv
load_dotenv()  # this loads all variables from .env

from config import Config
from mpesa import mpesa_bp
from mpesa.stk_push import stk_bp
from mpesa.callback import callback_bp

app = Flask(__name__)
app.config.from_object(Config)

# Register blueprints
app.register_blueprint(mpesa_bp)
app.register_blueprint(stk_bp)
app.register_blueprint(callback_bp)

if __name__ == "__main__":
    app.run(debug=True)
