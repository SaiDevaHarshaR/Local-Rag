from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings

DB_PATH = "db/"

def get_retriever():
    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en"
    )

    db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )

    return db.as_retriever(search_kwargs={"k": 3})