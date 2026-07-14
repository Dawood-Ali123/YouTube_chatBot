from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
load_dotenv()
def load_retriever(
    search_type="similarity"
):
    embeddings=HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_store=FAISS.load_local(
        "Youtube_vectore_db",
        embeddings,
        allow_dangerous_deserialization=True

    )
    reteriever=vector_store.as_retriever(
        search_type=search_type,
        search_kwargs={
            "k":4,
            "fetch_k":10,
            "lambda_mult":0.5
        }
    )
    return reteriever
