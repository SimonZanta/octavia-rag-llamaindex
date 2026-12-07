import os

from dotenv import load_dotenv
from llama_index.core import Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.google_genai import GoogleGenAI

load_dotenv()

OLLAMA_URL = os.environ.get('OLLAMA_URL', 'http://127.0.0.1:11434')
DOCS_PATH = os.environ.get('DOCS_PATH', '/home/simon/workspace/rag-octavia/doc/octavia3-facelift-owners-manual-07-2019-en.pdf')
COLLECTION = os.environ.get('COLLECTION', 'octavia3')

Settings.embed_model = OllamaEmbedding(model_name="nomic-embed-text", base_url=OLLAMA_URL)
Settings.llm = GoogleGenAI(model="gemini-3.5-flash-lite")
