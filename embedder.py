from sentence_transformers import SentenceTransformer
import numpy as np

def get_embeddings(sentences, model_name="paraphrase-multilingual-MiniLM-L12-v2"):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(sentences, convert_to_numpy=True)
    return embeddings
