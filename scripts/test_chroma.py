import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="helm_tech_knowledge_base"
)

print("Coleção criada com sucesso!")
print(f"Total de documentos: {collection.count()}")