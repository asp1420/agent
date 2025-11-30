import os
import warnings

from langchain_text_splitters.markdown import MarkdownHeaderTextSplitter
from langchain_community.vectorstores import FAISS
from core.helpers.embedding import get_embedding
from utils.taketime import timeit
from core.conts import db as vdb
from core.messages import rmsg
from utils.logger import Logger


warnings.filterwarnings("ignore")

@timeit
def add_description_vector_store(collection_name: str, data: str) -> None:
    headers = [("##", "Header 1")]
    embedding = get_embedding()
    splitter = MarkdownHeaderTextSplitter(headers, return_each_line=False)
    documents = splitter.split_text(text=data)
    vector_store = FAISS.from_documents(documents=documents, embedding=embedding)
    vector_store.save_local(os.path.join(vdb.VECTOR_DB_PATH, collection_name))
    Logger.info(rmsg.SAVED_DOCUMENTS_IN_DB)
