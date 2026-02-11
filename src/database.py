from pymongo import MongoClient
from config.settings import MONGO_URI

client = MongoClient(MONGO_URI)
db = client["job_matcher"]

resumes_col = db["resumes"]
results_col = db["results"]

def save_result(doc):
    results_col.insert_one(doc)
