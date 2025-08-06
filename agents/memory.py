
from chromadb import Client
from chromadb.config import Settings

client = Client(Settings(anonymized_telemetry=False))
collection = client.create_collection("claude_memory")

def store_memory(id, text):
    collection.add(documents=[text], ids=[id])

def query_memory(query):
    return collection.query(query_texts=[query], n_results=3)
