from dotenv import load_dotenv
import os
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

working_dir = os.path.dirname(os.path.abspath(__file__))
print(working_dir)

parent_dir = os.path.dirname(working_dir)
print(parent_dir)

data_dir = f"{parent_dir}/data"
print(data_dir)

vector_db_dir = f"{parent_dir}/vector_db"
print(vector_db_dir)

embedding = HuggingFaceEmbeddings()
text_splitter = CharacterTextSplitter(chunk_size = 2000, chunk_overlap=200)
chapters_vector_db_dir = f"{parent_dir}/chapters_vector_db"

def vectorize_book_and_store_to_db(class_subject_name, vector_db_name):
    book_dir = f"{data_dir}/{class_subject_name}"
    vector_db_path = f"{vector_db_dir}/{vector_db_name}"
    loader = DirectoryLoader(path=book_dir, glob="./*.pdf", loader_cls=UnstructuredFileLoader)
    documents = loader.load()
    text_chunks = text_splitter.split_documents(documents)
    Chroma.from_documents(documents=text_chunks, embedding=embedding, persist_directory=vector_db_path)
    print(f"{class_subject_name} saved to vector db: {vector_db_name}")
    return 0


def vectorize_chapters(class_subject_name):
    book_dir = f"{data_dir}/{class_subject_name}"
    for chapter in os.listdir(book_dir):
        if not chapter.endswith('.pdf'):
            continue
        chapter_name = chapter[:-4]
        chapter_pdf_path = f"{book_dir}/{chapter}"
        loader = UnstructuredFileLoader(chapter_pdf_path)
        documents = loader.load()
        texts = text_splitter.split_documents(documents)
        Chroma.from_documents(documents=texts, embedding=embedding, persist_directory=f"{chapters_vector_db_dir}/{chapter_name}")
        print(f"{chapter_name} chapter vectorized")
    return 0