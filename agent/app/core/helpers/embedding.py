import torch
import threading

from sentence_transformers import SentenceTransformer
from langchain.embeddings.base import Embeddings
from utils.logger import Logger
from core.messages import amsg, emsg
from numpy import ndarray
from typing import Any


_embedding_lock = threading.Lock()
_global_embedding = None


class AgentEmbeddings(Embeddings):
    def __init__(self, model_name: str) -> None:
        torch.set_default_tensor_type(torch.FloatTensor)
        self.model = SentenceTransformer(model_name)
        self.model = self.model.to('cpu')
    
    def embed_documents(self, texts)-> ndarray:
        return self.model.encode(texts, normalize_embeddings=False)
    
    def embed_query(self, text) -> Any:
        return self.model.encode([text], normalize_embeddings=False)[0]


def get_embedding() -> AgentEmbeddings:
    global _global_embedding
    
    if _global_embedding is not None:
        return _global_embedding

    with _embedding_lock:
        if _global_embedding is not None:
            return _global_embedding

        try:
            Logger.info(amsg.LOADING_EMBEDDING)
            torch.set_default_dtype(torch.float32)
            torch.set_default_device('cpu')

            _global_embedding = AgentEmbeddings('sentence-transformers/all-MiniLM-L6-v2')
            Logger.info(amsg.LOADED_EMBEDDING)
            return _global_embedding
        except Exception as e:
            Logger.critical(emsg.EMBEDDING_LOADING_ERROR.format(e))
            raise
