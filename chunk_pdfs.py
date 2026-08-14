from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_files = [
    "papers/Article1_Quantum_Computing.pdf", 
    "papers/Article2_Sustainable_Energy.pdf"
]

# Sử dụng RecursiveCharacterTextSplitter - phổ biến nhất trong LangChain
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,      # Kích thước mỗi chunk (ký tự)
    chunk_overlap=50,    # Độ gối lặp giữa các chunk để giữ ngữ cảnh
    length_function=len,
    separators=["\n\n", "\n", " ", ""] # Thứ tự ưu tiên cắt
)

for pdf_file in pdf_files:
    print(f"========== PROCESSING: {pdf_file} ==========")
    # 1. Load PDF
    loader = PyPDFLoader(pdf_file)
    docs = loader.load()
    
    # 2. Chia nhỏ (Chunking)
    chunks = text_splitter.split_documents(docs)
    
    print(f"-> Created {len(chunks)} chunks.\n")
    
    # In ra một số chunk để kiểm tra
    for i, chunk in enumerate(chunks):
        print(f"--- Chunk {i+1} ---")
        print(chunk.page_content.strip())
        print("-" * 40)
    print("\n")
