import os
from pymongo import MongoClient

class MongoDBClient:
    def __init__(self):
        self.uri = os.getenv("MONGODB_URI")
        self.db_name = os.getenv("DB_NAME")
        self.client = MongoClient(self.uri)
        self.db = self.client[self.db_name]

    def get_collection(self, name_env: str):
        name = os.getenv(name_env)
        if not name:
            raise ValueError(f"Variável {name_env} não definida.")
        return self.db[name]

    def close(self):
        self.client.close()
