import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="helm_tech_knowledge_base"
)

result = collection.get()

print("IDs:")
print(result["ids"])

print()
print("Metadados:")
print(result["metadatas"])

print()
print("Total:")
print(len(result["ids"]))