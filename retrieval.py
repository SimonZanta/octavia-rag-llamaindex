import logging

import chromadb  # client, collections
from llama_index.core import StorageContext, VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.readers.file import PyMuPDFReader
from llama_index.vector_stores.chroma import ChromaVectorStore  # the LlamaIndex adapter

from config import COLLECTION, DOCS_PATH

logging.getLogger("httpx").setLevel(logging.WARNING)

fileContents = PyMuPDFReader().load_data(file_path=DOCS_PATH)
chunks = SentenceSplitter(chunk_size=512, chunk_overlap=50).get_nodes_from_documents(documents=fileContents)

chromaClient = chromadb.PersistentClient()

try:
    chromaClient.delete_collection(COLLECTION)
except Exception as e:
    print('Unable to remove collection: ' + COLLECTION + " exception: " + str(e))

collection = chromaClient.get_or_create_collection(COLLECTION)

vectorStore = ChromaVectorStore(chroma_collection=collection)
storageContext = StorageContext.from_defaults(vector_store=vectorStore)

VectorStoreIndex(chunks, storage_context=storageContext, show_progress=True)

print(str(collection.count()) + ':' + str(len(chunks)))
