#Previously we retrieve top docs (some are garbage)
#so, Add a mini AI model that:
#Takes (query, document)
#Scores how relevant it is

# Query → Retrieve 10 docs → Re-rank → Pick best 3 → Send to LLM
#pip install sentence-transformers
from sentence_transformers import CrossEncoder

model = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def rerank(query, documents):
    pairs = [(query, doc) for doc in documents]

    scores = model.predict(pairs)

    ranked = sorted(
        zip(documents, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [doc for doc, _ in ranked[:3]]

#WHAT THIS DOES
#
#Takes query + docs
#Scores each doc
#Sorts by relevance
#Returns top 3