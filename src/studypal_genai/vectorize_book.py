from dotenv import load_dotenv
#for LLM Call
from langchain_groq import ChatGroq

#for loading the documents from directory and opening
from langchain_community.document_loaders import DirectoryLoader, UnstructuredFileLoader

# for chunking the documents
from langchain_text_splitters import CharacterTextSplitter

# for creating the embeddings for both the documents and the user query
from langchain_huggingface import HuggingFaceEmbeddings

# for vector database
from langchain_chroma import Chroma

load_dotenv(override=True)

