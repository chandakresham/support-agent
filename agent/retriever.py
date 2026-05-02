#  Retriever (FAISS)

import faiss
import os
import numpy as np
from sentence_transformers import SentenceTransformer

model=SentenceTransformer("all-MiniLM-L6-v2")

documents=[]
doc_embedding=None
index=None

def load_corpus(folder="data"):
    global documents,doc_embeddings,index

    for file in os.listdir(folder):
        with open(os.path.join(folder,file),"r",encoding="utf-8") as f:
            text=f.read()
            documents.append(text)
        # Docs to Embeddings
        doc_embeddings=model.encode(documents)
        print(doc_embeddings.shape)
        # faiss-> Fast similarity search
        # faiss uses L2 distance (Euclidean distance) for comparing vectors. The IndexFlatL2 is a simple index that computes the L2 distance between vectors.
        index=faiss.IndexFlatL2(doc_embeddings.shape[1])
        index.add(np.array(doc_embeddings))

def retrieve_docs(query,k=3):
    # Query -> vector: Word embeddings
    query_vec=model.encode([query])
    # D: Distance and I: indices of best matches
    D,I=index.search(np.array(query_vec),k)
    results=[documents[i] for i in I[0]]
    return results



