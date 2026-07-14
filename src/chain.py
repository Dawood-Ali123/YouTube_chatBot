from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from src.retiriever import load_retriever
from src.prompts import YOUTUBE_CHAT_PROMPT
load_dotenv()
def create_chain():
    retriever=load_retriever(
        search_type="mmr"
    )
    llm=ChatGoogleGenerativeAI(
        model="gemini-2.5-flash"
    )
    parser=StrOutputParser()
    chain = (
        {
            "context":retriever,
            "question":lambda x: x
        }
        |
        YOUTUBE_CHAT_PROMPT
        |
        llm
        |
        parser
    )
    return chain
