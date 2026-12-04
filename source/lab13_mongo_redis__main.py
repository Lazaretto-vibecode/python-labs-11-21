import json
from pymongo import MongoClient
from redis import Redis

mongo = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=3000)
collection = mongo.lab13.tasks
cache = Redis(host="localhost", port=6379, decode_responses=True)

def list_tasks():
    saved = cache.get("tasks")
    if saved:
        print("Данные из Redis")
        return json.loads(saved)
    items = list(collection.find({}, {"_id": 0}))
    cache.setex("tasks", 60, json.dumps(items, ensure_ascii=False))
    print("Данные из MongoDB")
    return items

collection.delete_many({"title": "Изучить MongoDB"})
collection.insert_one({"title": "Изучить MongoDB", "done": False})
cache.delete("tasks")
print(list_tasks())
print(list_tasks())
collection.update_one({"title": "Изучить MongoDB"}, {"$set": {"done": True}})
cache.delete("tasks")
print(list_tasks())
collection.delete_one({"title": "Изучить MongoDB"})
cache.delete("tasks")
