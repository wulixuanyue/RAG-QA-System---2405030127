import os
from document_loader import load_documents_from_folder
from vector_db import VectorDB
from rag_chain import RAGChain

def test_ollama_connection():
    from langchain.llms import Ollama
    try:
        llm = Ollama(model="deepseek-r1:7b")
        response = llm("Hello, how are you?")
        print("Ollama connection test passed!")
        print(f"Response: {response[:100]}...")
        return True
    except Exception as e:
        print(f"Ollama connection test failed: {e}")
        return False

def main():
    print("Testing Ollama connection...")
    if not test_ollama_connection():
        print("Please ensure Ollama is running and deepseek-r1:7b model is downloaded.")
        return
    
    docs_folder = "./documents"
    if not os.path.exists(docs_folder):
        os.makedirs(docs_folder)
        print(f"Created documents folder at {docs_folder}")
        print("Please add PDF or DOCX documents to the folder before running.")
        return
    
    print(f"Loading documents from {docs_folder}...")
    documents, filenames = load_documents_from_folder(docs_folder)
    
    if not documents:
        print("No documents found in the documents folder.")
        return
    
    print(f"Loaded {len(documents)} documents")
    
    print("Creating vector database...")
    vdb = VectorDB()
    chunk_count = vdb.create_vector_db(documents, filenames)
    print(f"Created vector database with {chunk_count} text chunks")
    
    retriever = vdb.db.as_retriever(search_kwargs={"k": 3})
    rag_chain = RAGChain(retriever)
    
    print("\nRAG问答系统已就绪！")
    print("输入 'quit' 退出\n")
    
    while True:
        question = input("问题: ")
        if question.lower() == 'quit':
            break
        
        answer = rag_chain.ask(question)
        print(f"答案: {answer}\n")

if __name__ == "__main__":
    main()