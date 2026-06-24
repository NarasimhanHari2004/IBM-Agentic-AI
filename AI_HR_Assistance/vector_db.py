import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

documents = []
for filename in os.listdir("documents"):
    path = os.path.join("documents", filename)
    loader = TextLoader(path)
    docs = loader.load()
    documents.extend(docs)
print(f"Loaded {len(documents)} documents.")

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50) # Divide to 500 character chunks with 50 character overlap
chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_db = FAISS.from_documents(chunks, embeddings)

vector_db.save_local("hr_vector_db") # Save the vector database locally for later use else it will be lost when closed
print("DB saved locally as 'hr_vector_db'")