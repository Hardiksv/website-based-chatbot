from crawler.crawler import fetch_website_content
from processing.text_processor import chunk_text
from embeddings.vector_store import VectorStore
from qa.qa_chain import QAChain

url = "https://docs.python.org/3/tutorial/"

data = fetch_website_content(url)

chunks = chunk_text(
    text=data["text"],
    metadata={
        "source": data["source_url"],
        "title": data["title"]
    }
)

store = VectorStore()
store.build_index(chunks)

qa = QAChain()

# ✅ Valid question
contexts = store.similarity_search("What is Python?", top_k=4)
answer = qa.answer("What is Python?", contexts)
print("\nVALID QUESTION ANSWER:\n", answer)

# ❌ Invalid question (not on website)
contexts = store.similarity_search("Who created Python?", top_k=4)
answer = qa.answer("Who created Python?", contexts)
print("\nINVALID QUESTION ANSWER:\n", answer)
