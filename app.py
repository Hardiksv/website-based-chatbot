import streamlit as st

from crawler.crawler import fetch_website_content
from processing.text_processor import chunk_text
from embeddings.vector_store import VectorStore
from qa.qa_chain import QAChain
from qa.memory import init_memory, add_to_memory, get_memory_context


st.set_page_config(page_title="Website Chatbot", layout="wide")

st.title("🌐 Website-Based AI Chatbot")
st.write("Ask questions strictly based on a given website.")

# ------------------ SESSION STATE ------------------
if "indexed" not in st.session_state:
    st.session_state.indexed = False

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

init_memory(st.session_state)

# ------------------ SIDEBAR ------------------
st.sidebar.header("Website Indexing")

url = st.sidebar.text_input("Enter Website URL")

if st.sidebar.button("Index Website"):
    if not url:
        st.sidebar.error("Please enter a valid URL")
    else:
        try:
            with st.spinner("Fetching website content..."):
                data = fetch_website_content(url)

            with st.spinner("Processing and chunking text..."):
                chunks = chunk_text(
                    text=data["text"],
                    metadata={
                        "source": data["source_url"],
                        "title": data["title"]
                    }
                )

            with st.spinner("Creating embeddings and vector index..."):
                store = VectorStore()
                store.build_index(chunks)

            st.session_state.vector_store = store
            st.session_state.indexed = True
            st.sidebar.success("Website indexed successfully!")

        except Exception as e:
            st.sidebar.error(str(e))

# ------------------ CHAT INTERFACE ------------------
st.subheader("Chat")

if not st.session_state.indexed:
    st.info("Please index a website first.")
else:
    user_question = st.text_input("Ask a question about the website")

    if st.button("Ask"):
        if not user_question.strip():
            st.warning("Please enter a question.")
        else:
            store = st.session_state.vector_store
            qa = QAChain()

            with st.spinner("Searching and generating answer..."):
                contexts = store.similarity_search(user_question)
                memory_context = get_memory_context(st.session_state)
                answer = qa.answer(
                    question=user_question,
                    contexts=contexts,
                    memory=memory_context
                )

            add_to_memory(st.session_state, user_question, answer)

            st.markdown("### 🤖 Answer")
            st.write(answer)

            # Show conversation history
            with st.expander("Conversation History"):
                for turn in st.session_state.chat_history:
                    st.markdown(f"**Q:** {turn['question']}")
                    st.markdown(f"**A:** {turn['answer']}")
