from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_chroma import Chroma

class VectorDB:
    def __init__(self, persist_directory="./chroma_db"):
        self.persist_directory = persist_directory
        self.embedding = OllamaEmbeddings(model="nomic-embed-text")
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
    
    def create_vector_db(self, documents, filenames):
        chunks = []
        metadatas = []
        
        for doc, filename in zip(documents, filenames):
            doc_chunks = self.text_splitter.split_text(doc)
            chunks.extend(doc_chunks)
            metadatas.extend([{"source": filename} for _ in doc_chunks])
        
        self.db = Chroma.from_texts(
            texts=chunks,
            embedding=self.embedding,
            metadatas=metadatas,
            persist_directory=self.persist_directory
        )
        return len(chunks)
    
    def load_vector_db(self):
        self.db = Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embedding
        )
        return self.db
    
    def similarity_search(self, query, k=3):
        if hasattr(self, 'db'):
            results = self.db.similarity_search(query, k=k)
            return results
        return []
    
    def get_document_count(self):
        if hasattr(self, 'db'):
            return self.db._collection.count()
        return 0