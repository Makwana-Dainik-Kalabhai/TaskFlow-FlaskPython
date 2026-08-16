import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = "task-manager-secret-key"
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///tasks.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False