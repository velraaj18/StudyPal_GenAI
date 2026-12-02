from dotenv import load_dotenv
import os
#for LLM Call
from langchain_groq import ChatGroq

#for loading the documents from directory and opening
from langchain_community.document_loaders import DirectoryLoader, PyMuPDFLoader

# for chunking the documents
from langchain_text_splitters import CharacterTextSplitter

# for creating the embeddings for both the documents and the user query
from langchain_huggingface import HuggingFaceEmbeddings

# for vector database
from langchain_chroma import Chroma

load_dotenv(override=True)

working_dir = os.path.dirname(os.path.abspath(__file__))
print(working_dir)

parent_dir = os.path.dirname(working_dir)
print(parent_dir)

data_dir = f"{parent_dir}/data"
print(data_dir)

vector_db_dir = f"{parent_dir}/vector_db"
print(vector_db_dir)

embeddings = HuggingFaceEmbeddings()
text_splitter = CharacterTextSplitter(chunk_size = 2000, chunk_overlap=200)

def vectorize_book_and_store(cls_subject_name: str, vector_db_name: str):
    book_dir = f"{data_dir}/{cls_subject_name}"
    print(book_dir)
    vector_db_path = f"{vector_db_dir}/{vector_db_name}"
    doc_loader = DirectoryLoader(
        path= book_dir,
        glob="./*.pdf",
        loader_cls=PyMuPDFLoader
    )
    documents = doc_loader.load()
    print(f"Loaded {len(documents)} documents")

    text_chunks = text_splitter.split_documents(documents)
    print(f"Created {len(text_chunks)} chunks")

    vector_store = Chroma.from_documents(documents=text_chunks, embedding=embeddings, persist_directory=vector_db_path)
    print("Documents successfully stored in ChromaDB")

    return vector_store


vectorize_book_and_store("class_12/biology", "subject")