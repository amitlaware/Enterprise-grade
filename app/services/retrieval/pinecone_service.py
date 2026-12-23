
import logfire
from pinecone import Pinecone
from app.config import settings
from app.services.retrieval.embedding import embed_query


# Initialize Pinecone Client
client = Pinecone(api_key=settings.PINECONE_API_KEY)

index = client.Index(settings.PINECONE_INDEX)


def search_enterprise_knowledge(query: str, limit: int = 8):
    """
    Performs a high-precision search in the enterprise knowledge base.
    Uses Pinecone vector similarity search.
    """
    try:
        query_vector = embed_query(query)

        response = index.query(
            vector=query_vector,
            top_k=limit,
            include_metadata=True
        )

        results = []
        for res in response.matches:
            results.append({
                "content": res.metadata.get("text", ""),
                "source": res.metadata.get("source", "Unknown"),
                "score": res.score
            })

        return results

    except Exception as e:
        logfire.error(f"❌ Pinecone Search Failed: {e}")
        return []
