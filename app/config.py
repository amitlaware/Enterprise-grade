import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()







class Settings:
    GEMINI_API_KEY=os.getenv("GEMINI_API_KEY") 
    PINECONE_API_KEY=os.getenv("PINECONE_API_KEY")
    # PINECONE_CLUSTER_ENDPOINT=os.getenv("PINECONE_CLUSTER_ENDPOINT")
   
    PINECONE_INDEX_HOST =os.getenv("PINECONE_INDEX_HOST")
    PINECONE_INDEX_NAME=os.getenv("PINECONE_INDEX_NAME")
   

    GROQ_API_KEY=os.getenv("GROQ_API_KEY")
    GROQ_MODEL = "llama-3.3-70b-versatile"
    GROQ_FALLBACK_API_KEY = os.getenv("GROQ_FALLBACK_API_KEY")

settings = Settings()


