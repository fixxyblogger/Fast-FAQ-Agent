import json
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")
COLLECTION = os.getenv("COLLECTION_NAME")

client = MongoClient(MONGO_URI)

db = client[DB_NAME]
collection = db[COLLECTION]

with open("data/faq.json", "r", encoding="utf-8") as f:
    data = json.load(f)

collection.delete_many({})  # clear old data
collection.insert_many(data)

print("FAQ imported successfully")