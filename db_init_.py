import pandas as pd
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["MESDEV"]
collection = db.staff

def init_db_from_csv():
    # Charge les données depuis work.csv si la collection est vide[cite: 1]
    if collection.count_documents({}) == 0:
        data = pd.read_csv("work.csv")
        collection.insert_many(data.to_dict('records'))

def get_staff():
    return list(collection.find())

def update_leave(name):
    # Cherche l'employé et retire 1 jour de congé
    user = collection.find_one({"employes": name})
    if user and user.get('congees', 0) > 0:
        new_total = user['congees'] - 1
        collection.update_one({"employes": name}, {"$set": {"congees": new_total}})
        return new_total
    return None

# Initialisation au premier import
init_db_from_csv()