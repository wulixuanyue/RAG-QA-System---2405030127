import streamlit as st
import os
import tempfile
from document_loader import load_document
from vector_db import VectorDB
from rag_chain import RAGChain

st.set_page_config(page_title="RAG智能问答系统", page_icon="📚", layout="wide")

def init_session_state():
    if 'vector_db' not in st.session_state:
        st.session_state.vector_db = None
    if 'rag_chain' not in st.session_state:
        st.session_state.rag_chain = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'uploaded_files' not in st.session_state:
        st.session_state.uploaded_files = []
    if 'chunk_count' not in st.session_state:
        st.session_state.chunk_count = 0

def load_embedding_model():
    try:
        from langchain.embeddings import OllamaEmbeddings
        embedding = OllamaEmbeddings(model="nomic-embed-text")
        return embedding
    except Exception as e:
        st.error(f"加载嵌入模型失败: {e}")
        return None

def load_llm_model():
    try:
        from langchain.llms import Ollama
        llm = Ollama(model="deepseek-r1:7b")
        return llm
    except Exception as e:
        st.error(f"加载LLM模型失败: {e}")
        return None

def main():
    init_session_state()
    
    st.title("📚 RAG智能问答系统")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("文档上传")
        
        uploaded_files = st.file_uploader(
            "上传PDF或DOCX文件",
            type=["pdf", "docx"],
            accept_multiple_files=True
        )
        
        if uploaded_files:
            st.session_state.uploaded_files = uploaded_files
        
        if st.button("📥 构建知识库"):
            if not uploaded_files:
                st.warning("请先上传文档")
                return
            
            with st.spinner("正在处理文档..."):
                documents = []
                filenames = []
                
                for uploaded_file in uploaded_files:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as temp_file:
                        temp_file.write(uploaded_file.getvalue())
                        temp_file_path = temp_file.name
                    
                    text = load_document(temp_file_path)
                    os.unlink(temp_file_path)
                    
                    if text.strip():
                        documents.append(text)
                        filenames.append(uploaded_file.name)
                
                if not documents:
                    st.error("未能提取任何文档内容")
                    return
                
                vdb = VectorDB()
                chunk_count = vdb.create_vector_db(documents, filenames)
                st.session_state.vector_db = vdb
                st.session_state.chunk_count = chunk_count
                
                retriever = vdb.db.as_retriever(search_kwargs={"k": 3})
                st.session_state.rag_chain = RAGChain(retriever)
                st.session_state.chat_history = []
                
                st.success(f"知识库构建成功！\n文档数量: {len(filenames)}\n文本块数量: {chunk_count}")
        
        st.subheader("知识库状态")
        st.info(f"已上传文档: {len(st.session_state.uploaded_files)}")
        st.info(f"文本块数量: {st.session_state.chunk_count}")
        
        if st.button("🗑️ 清空知识库"):
            st.session_state.vector_db = None
            st.session_state.rag_chain = None
            st.session_state.chat_history = []
            st.session_state.uploaded_files = []
            st.session_state.chunk_count = 0
            st.success("知识库已清空")
    
    with col2:
        st.subheader("问答交互")
        
        if st.session_state.rag_chain is None:
            st.info("请先上传文档并构建知识库")
        else:
            for msg in st.session_state.chat_history:
                if msg["role"] == "user":
                    st.chat_message("user").write(msg["content"])
                else:
                    st.chat_message("assistantistant").write(msg["content"])
            
            user_input = st.text_input("输入问题:", key="question_input")
            
            if st.button("提问") and user_input.strip():
                with st.spinner("正在思考..."):
                    answer = st.session_state.rag_chain.ask(user_input)
                
                st.session_state.chat_history.append({"role": "user", "content": user_input})
                st.session_state.chat_history.append({"role": "assistantistant", "content": answer})
                
                st.experimental_rerun()

if __name__ == "__main__":
    main()