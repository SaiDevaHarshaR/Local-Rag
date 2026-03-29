#Problem → Approach → Why → Tradeoffs → Improvements
from cache import get_cache, set_cache
from retriever import get_retriever
from generator import get_llm
from hybrid_retriever import get_hybrid_retriever
from reranker import rerank
#def rag_query(query):
    
  #  retriever = get_retriever()
   # llm = get_llm()

  #  docs = retriever.get_relevant_documents(query)

   # context = "\n\n".join([doc.page_content for doc in docs])
   # these are all removed because we are using BM25(hybrid retriever) and not vectorDB 
 #   prompt = f"""
#Answer the question using the context below.

#Context:
#{context}

#Question:
#{query}
#"""

   # response = llm.invoke(prompt)

   # return response, docs
# Again, the whole code above is unmarked because we are using hybrid retrieval(bm25 and semantic)
# instead of vectorDB

if __name__ == "__main__":
    while True:
        query = input("\nAsk: ")
        answer, docs = rag_query(query)

        print("\nAnswer:\n", answer)
        print("\nSources:")
        for d in docs:
            print("-", d.metadata)

#------------------------------------------------------------------------------------------------------------------------
def rag_query(query):
    cached = get_cache(query)
    if cached:
        return cached["answer"], cached["docs"]

    db, bm25, texts = get_hybrid_retriever()

    # BM25 search
    tokenized_query = query.split()
    bm25_scores = bm25.get_scores(tokenized_query)

    # Get top BM25 docs
    top_bm25 = sorted(
        range(len(bm25_scores)),
        key=lambda i: bm25_scores[i],
        reverse=True
    )[:2]

    bm25_docs = [texts[i] for i in top_bm25]

    # Vector search
    vector_docs = db.similarity_search(query, k=2)

    # Combine
    #context = "\n\n".join(
     #   bm25_docs + [doc.page_content for doc in vector_docs]
    #)
    #removed coz we using reranker
    all_docs = bm25_docs + [doc.page_content for doc in vector_docs]

    top_docs = rerank(query, all_docs)

    context = "\n\n".join(top_docs)
    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)
    set_cache(query, {
    "answer": response,
    "docs": docs
    })

    return response, docs


