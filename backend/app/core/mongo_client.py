from pymongo import MongoClient
client = MongoClient("mongodb://mongodb:27017/")
mongo_db = client["im_db"]
signals_collection = mongo_db["signals"]