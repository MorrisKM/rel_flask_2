from dotenv import load_dotenv
import os

load_dotenv()
class Config():
  SECRET_KEY = os.getenv('SECRET_KEY')
  SQLALCHEMY_TRACK_MODIFICATIONS= False

class DevCofig(Config):
  SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
  SQLALCHEMY_ECHO = True
  DEBUG = True