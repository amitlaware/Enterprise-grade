
from pinecone import Pinecone, ServerlessSpec
from config import settings

pc = Pinecone(api_key=settings.PINECONE_API_KEY)

index_name = "enterprisegradek8s"

# Check whether index already exists
existing_indexes = pc.list_indexes().names()

if index_name not in existing_indexes:
    pc.create_index(
        name=index_name,
        dimension=3072,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )
    print("Index creation requested successfully!")
else:
    print("Index already exists!")

