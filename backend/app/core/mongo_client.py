from pymongo import MongoClient
client = MongoClient("mongodb://localhost:27017/")
mongo_db = client["im_db"]
signals_collection = mongo_db["signals"]