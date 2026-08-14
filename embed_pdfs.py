from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

pdf_files = [
    "papers/Article1_Quantum_Computing.pdf", 
    "papers/Article2_Sustainable_Energy.pdf"
]

print("1. LOADING AND CHUNKING PDF...")
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
    length_function=len,
    separators=["\n\n", "\n", " ", ""]
)

all_chunks = []
for pdf_file in pdf_files:
    loader = PyPDFLoader(pdf_file)
    docs = loader.load()
    chunks = text_splitter.split_documents(docs)
    all_chunks.extend(chunks)

print(f"-> Created {len(all_chunks)} chunks total.\n")

print("2. INITIALIZING EMBEDDING MODEL...")
# Using HuggingFace's open source model "all-MiniLM-L6-v2"
embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

print("3. EMBEDDING AND SAVING TO FAISS DATABASE...")
# FAISS (Facebook AI Similarity Search) is a very fast and lightweight Vector Database
vector_db = FAISS.from_documents(all_chunks, embeddings_model)

# Save the Vector Database locally to avoid re-embedding later
vector_db.save_local("faiss_index")

print("-> SUCCESS! Database saved to 'faiss_index' directory.\n")

print("4. TESTING SEARCH...")
query = "What are the applications of quantum computing?"
print(f"Query: {query}")
# Find top 2 chunks that are most similar to the query
results = vector_db.similarity_search(query, k=2)

for i, doc in enumerate(results):
    print(f"\n--- Top {i+1} Result ---")
    print(doc.page_content.strip())
