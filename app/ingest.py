from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
import pickle
from rank_bm25 import BM25Okapi

import os

DATA_PATH = "data/"
DB_PATH = "db/"

def ingest():
    documents = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(DATA_PATH, file))
            documents.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    docs = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en"
    )

    db = Chroma.from_documents(
        docs,
        embeddings,
        persist_directory=DB_PATH
    )

    db.persist()
    texts = [doc.page_content for doc in docs]
    tokenized = [t.split() for t in texts]

    bm25 = BM25Okapi(tokenized)

    with open("bm25.pkl", "wb") as f:
       pickle.dump(bm25, f)
    print("✅ Ingestion complete")

if __name__ == "__main__":
    ingest()

