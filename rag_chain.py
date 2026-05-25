from langchain.chains import ConversationalRetrievalChain
from langchain_community.llms import Ollama
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

class RAGChain:
    def __init__(self, retriever, model_name="deepseek-r1:7b"):
        self.llm = Ollama(model=model_name)
        
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        self.prompt_template = """
        你是一个基于文档的问答助手。请严格根据提供的参考文档内容回答问题。
        
        参考文档：
        {context}
        
        问题：
        {question}
        
        请务必遵循以下规则：
        1. 只使用文档中提供的信息进行回答
        2. 如果文档中没有相关信息，请明确说"文档中未找到相关答案"
        3. 回答要简洁明了，直接针对问题
        """
        
        self.prompt = PromptTemplate(
            template=self.prompt_template,
            input_variables=["context", "question"]
        )
        
        self.chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=retriever,
            memory=self.memory,
            combine_docs_chain_kwargs={"prompt": self.prompt},
            verbose=False
        )
    
    def ask(self, question):
        try:
            response = self.chain({"question": question})
            return response["answer"]
        except Exception as e:
            return f"Error: {str(e)}"
    
    def clear_memory(self):
        self.memory.clear()
    
    def get_history(self):
        return self.memory.chat_memory.messages