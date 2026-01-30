📌 Project Overview

This project is an AI-powered, website-based chatbot that allows users to ask questions strictly grounded in the content of a given website.

The system:

Accepts a website URL

Crawls and extracts meaningful textual content

Converts the content into embeddings

Stores embeddings in a vector database

Answers user questions using only the website’s content

Prevents hallucinations by returning a fixed fallback response when information is not available

This project follows a Retrieval-Augmented Generation (RAG) architecture with strong grounding guarantees.

🏗️ Architecture Overview

High-level flow:

User provides a website URL

Website content is fetched and cleaned

Text is split into overlapping semantic chunks

Chunks are converted into embeddings

Embeddings are stored in a FAISS vector database

User queries are matched against stored embeddings

Retrieved content is passed to an LLM

The LLM answers strictly based on retrieved website content

If no relevant content is found, the chatbot responds:

“The answer is not available on the provided website.”

🧰 Tech Stack & Frameworks
Programming Language

Python 3.10+

UI

Streamlit

AI / ML Components

Embeddings: SentenceTransformers (all-MiniLM-L6-v2)

Vector Database: FAISS (local, persistent)

LLM: Phi (local model via Ollama)

Libraries Used

langchain

langchain-community

sentence-transformers

faiss-cpu

beautifulsoup4

requests

streamlit

🤖 LLM Choice & Justification

Model Used: Phi (via Ollama, local)

Why Phi?

Runs locally without API keys or paid services

Lightweight and suitable for limited hardware

Deterministic behavior (temperature = 0)

Full control over hallucination prevention

This choice ensures:

Zero dependency on external APIs

No hardcoded secrets

Full reproducibility

📐 Embedding Strategy

Website text is split into overlapping chunks (default: 800 characters with overlap)

Each chunk is embedded using all-MiniLM-L6-v2

Embeddings are stored in a FAISS index

Embeddings are persisted and reused (not regenerated per query)

Each chunk includes metadata:

Source URL

Page title

❌ Hallucination Prevention Strategy

Hallucination prevention is enforced at three levels:

Retrieval Filtering

Only semantically relevant chunks are retrieved using vector similarity

Prompt Constraints

The LLM is explicitly instructed to use only website content

Post-Generation Validation

Keyword overlap between the generated answer and retrieved website content is validated

If grounding is insufficient, a fixed fallback response is returned

This guarantees strict adherence to website-only information.

💬 Short-Term Memory (Conversation Context)

Session-based conversational memory is implemented using Streamlit’s session_state

Memory is limited to the current user session

Used only to maintain conversational continuity

Factual grounding always relies on website content, not memory

🖥️ User Interface

The Streamlit application allows users to:

Enter any website URL

Index the website content

Ask questions via a chat interface

View chatbot responses clearly

See conversation history for the current session

▶️ How to Run Locally
1. Clone the repository
git clone <your-github-repo-url>
cd website-chatbot

2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies
pip install -r requirements.txt

4. Install Ollama and pull model

Download Ollama from: https://ollama.com

ollama pull phi

5. Run the application
streamlit run app.py

⚠️ Assumptions & Limitations

Only HTML-based websites are supported

JavaScript-heavy or login-protected sites may be blocked

Single-page crawling (no deep multi-page crawling)

Designed for correctness over creativity

🚀 Future Improvements

Multi-page crawling within the same domain

Support for PDFs and other document formats

Improved semantic chunking

Deployment on Streamlit Cloud or Hugging Face Spaces

Better UI/UX enhancements
