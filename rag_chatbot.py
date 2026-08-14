import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# 1. Load API Key from .env file
from dotenv import load_dotenv
load_dotenv()

print("1. LOADING VECTOR DATABASE...")
# 2. Load FAISS database and HuggingFace Embeddings
embeddings_model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vector_db = FAISS.load_local(
    "faiss_index", 
    embeddings_model, 
    allow_dangerous_deserialization=True # Required for local FAISS loading
)

# Create a retriever that fetches the top 3 most relevant chunks
retriever = vector_db.as_retriever(search_kwargs={"k": 3})

print("2. INITIALIZING GROQ LLM...")
# 3. Initialize Groq LLM (using the latest Llama 3.1 model)
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# 4. Create Prompt Template for RAG
system_prompt = (
    "You are an assistant for question-answering tasks. "
    "Use the following pieces of retrieved context to answer the question. "
    "If you don't know the answer, say that you don't know. "
    "Keep the answer concise.\n\n"
    "Context:\n{context}"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
])

print("3. BUILDING RAG CHAIN USING LCEL...")
# 5. Create RAG Chain using modern LangChain Expression Language (LCEL)
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "input": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print("\n" + "="*50)
print("🤖 RAG CHATBOT IS READY! (Type 'exit' to quit)")
print("="*50 + "\n")

# 6. Chat Loop
while True:
    user_input = input("You: ")
    if user_input.lower() in ['exit', 'quit']:
        print("Goodbye!")
        break
        
    if not user_input.strip():
        continue
        
    print("Bot is thinking...")
    # Invoke the LCEL chain directly with the string input
    response = rag_chain.invoke(user_input)
    
    print(f"\nBot: {response}\n")
    print("-" * 50)
