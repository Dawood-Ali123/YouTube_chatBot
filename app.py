import streamlit as st

from src.igest import create_vectore_db
from src.chain import create_chain


st.set_page_config(
    page_title="YouTube Chatbot",
    page_icon="🎥",
    layout="wide"
)

# ---------------- Session State ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

if "video_info" not in st.session_state:
    st.session_state.video_info = {
        "title": "",
        "author": "",
        "thumbnail": None
    }

if "db_created" not in st.session_state:
    st.session_state.db_created = False

if "url" not in st.session_state:
    st.session_state.url = ""

# ---------------- Header ---------------- #

st.title("🎥 YouTube Chatbot")

st.write(
    "Paste a YouTube URL here and ask questions about the video."
)

# ---------------- Sidebar ---------------- #

with st.sidebar:

    st.header("⚙️ Settings")

    search_type = st.selectbox(
        "Retriever Type",
        [
            "similarity",
            "mmr"
        ]
    )

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.session_state.video_info = {
            "title": "",
            "author": "",
            "thumbnail": None
        }

        st.session_state.db_created = False

        st.session_state.url = ""

        st.rerun()

    st.divider()

    if st.session_state.video_info["thumbnail"]:

        st.image(
            st.session_state.video_info["thumbnail"],
            use_container_width=True
        )

    if st.session_state.video_info["title"]:

        st.write(
            f"📺 **{st.session_state.video_info['title']}**"
        )

        st.write(
            f"👤 {st.session_state.video_info['author']}"
        )

# ---------------- Show Old Messages ---------------- #

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )

# ---------------- URL Input ---------------- #

url = st.text_input(
    "Enter the YouTube URL...",
    key="url"
)

# ---------------- Create Database ---------------- #

if st.button("🚀 Create Knowledge Base"):

    if not url:

        st.warning(
            "Please enter a YouTube URL."
        )

    else:

        try:

            with st.spinner(
                "Creating vector database..."
            ):

                video_info = create_vectore_db(
                    url
                )

                st.session_state.video_info = video_info

                st.session_state.db_created = True

            st.success(
                "Knowledge base created successfully!"
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )

# ---------------- Chat Input ---------------- #

question = st.chat_input(
    "Ask a question about the video..."
)

# ---------------- Ask Question ---------------- #

if question:

    if not st.session_state.db_created:

        st.warning(
            "Please create the knowledge base first."
        )

    else:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):

            st.markdown(
                question
            )

        try:

            with st.spinner(
                "Thinking..."
            ):

                chain = create_chain()

                result = chain.invoke(
                    question
                )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": result
                }
            )

            with st.chat_message(
                "assistant"
            ):

                st.markdown(
                    result
                )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )



