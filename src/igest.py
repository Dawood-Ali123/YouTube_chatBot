from dotenv import load_dotenv
import yt_dlp
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import YoutubeLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
load_dotenv()
def get_video_info(url):
    ydl_opts = {
        "quiet": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            url,
            download=False
        )
        return {
            "title": info.get(
                "title",
                "Unknown Title"
            ),
            "author": info.get(
                "uploader",
                "Unknown Author"
            ),
            "thumbnail": info.get(
                "thumbnail",
                None
            )
        }
def create_vectore_db(url):

    loader = YoutubeLoader.from_youtube_url(
        url,
        add_video_info=False,
        language=["hi", "en"]
    )

    documents = loader.load()

    print(
        f"Loaded {len(documents)} documents"
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(
        documents
    )

    print(
        f"Total Chunks : {len(chunks)}"
    )

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectore_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    vectore_store.save_local(
        "Youtube_vectore_db"
    )

    print(
        "Vector Database created successfully"
    )

    video_info = get_video_info(
        url
    )

    return video_info