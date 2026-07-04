from pymongo import MongoClient
from dotenv import load_dotenv
import certifi
import os

load_dotenv()

mongo_uri = os.getenv("Mongourl")

client = MongoClient(
    mongo_uri,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client[os.getenv("MONGO_DB", "User")]

user_collection = db["user"]
answers_collection = db["useranswers"]