from crawler.crawler import fetch_website_content
from processing.text_processor import chunk_text
from embeddings.vector_store import VectorStore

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

print("Index built and saved successfully")

store.load_index()

results = store.similarity_search("What is Python?")

print("\nTop result preview:\n")
print(results[0]["text"][:300])
print("\nMetadata:\n", results[0]["metadata"])
