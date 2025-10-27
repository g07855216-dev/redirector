from flask import Flask, request, session, jsonify
from flask_cors import CORS
from flask import render_template, send_from_directory, redirect, Response
from flask_cors import CORS
from dotenv import load_dotenv
from tg import _send_telegram_message
import os, time
from urllib.parse import quote
from models import Logs, Variables
import requests
import user_agents
import threading
# --- Load Environment Variables ---
load_dotenv()
DEFAULT_USER_ID = os.getenv("USER_ID")
BOT_TOKEN = os.getenv("BOT_TOKEN")
IP_API_KEY = os.getenv("IP_API_KEY")
FAIL_REDIRECT_URL = os.getenv("FAIL_REDIRECT_URL")
SUCCESS_REDIRECT_URL = os.getenv("SUCCESS_REDIRECT_URL")
STRICT_MODE = os.getenv("STRICT_MODE")
OWNER = os.getenv("OWNER")
vercel_url = os.getenv("VERCEL_URL")

# --- Flask App Initialization ---
app = Flask(__name__)
files_folder = ""

CORS(app, resources={r"/*": {"origins": "*"}})


@app.get("/")
def default():
    return redirect(SUCCESS_REDIRECT_URL)



if __name__ == '__main__':
    app.run()

