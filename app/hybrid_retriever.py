from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from rank_bm25 import BM25Okapi

#added bm25 for Exact keyword match
#added Embeddings for semantic meaning

import os
import pickle

DB_PATH = "db/"
BM25_PATH = "bm25.pkl"


def load_bm25():
    with open(BM25_PATH, "rb") as f:
        return pickle.load(f)


def get_hybrid_retriever():
    # Dense retriever
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en"
    )

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    vector_docs = db.get()

    texts = vector_docs["documents"]

    # BM25
    tokenized = [doc.split() for doc in texts]
    bm25 = BM25Okapi(tokenized)

    return db, bm25, texts