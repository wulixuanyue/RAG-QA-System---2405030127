# RAG智能问答系统

基于Ollama本地大模型、LangChain框架和Streamlit构建的智能问答系统，能够学习指定文档并回答相关问题。

## 功能特点

- 支持PDF和DOCX文档上传
- 自动进行文档解析、文本分块和向量化
- 使用Chroma向量数据库存储文档向量
- 基于DeepSeek-R1大模型进行问答
- 支持多轮对话和上下文记忆
- 友好的Web交互界面

## 环境要求

- Python 3.10+
- Ollama (用于运行本地大模型)
- 至少8GB内存（建议16GB以上）

## 安装步骤

### 1. 安装Ollama

从官方网站下载并安装Ollama：
https://ollama.com/

### 2. 下载大模型

```bash
ollama pull deepseek-r1:7b
ollama pull nomic-embed-text
```

### 3. 创建虚拟环境并安装依赖

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 使用说明

### 运行Web应用

```bash
streamlit run app.py
```

### 使用流程

1. 在左侧面板上传PDF或DOCX文档
2. 点击"构建知识库"按钮处理文档
3. 在右侧问答区域输入问题并点击"提问"
4. 系统会基于上传的文档内容进行回答

### 命令行测试

```bash
python test_rag.py
```

## 关键技术点

### RAG流程

1. **文档加载**: 使用PyPDF2和python-docx读取PDF和DOCX文件
2. **文本分块**: 使用RecursiveCharacterTextSplitter进行分块（chunk_size=1000, chunk_overlap=200）
3. **向量化**: 使用Ollama内置的nomic-embed-text模型生成文本嵌入
4. **向量存储**: 使用Chroma向量数据库存储和检索
5. **问答链**: 使用ConversationalRetrievalChain连接检索器和大模型

### 系统提示词设计

系统提示词要求模型：
- 只使用提供的参考文档内容回答
- 如果文档中没有相关信息，明确说"文档中未找到相关答案"
- 回答简洁明了，直接针对问题

## 项目结构

```
RAG-QA-System/
├── app.py                 # Streamlit Web应用主文件
├── document_loader.py     # 文档加载模块
├── vector_db.py           # 向量数据库模块
├── rag_chain.py           # RAG问答链模块
├── test_rag.py            # 命令行测试脚本
├── requirements.txt       # 依赖清单
├── .gitignore             # Git忽略配置
├── documents/             # 示例文档目录
└── chroma_db/             # Chroma向量数据库目录（运行时生成）
```

## 项目效果截图

### 界面截图1 - 文档上传
![文档上传界面](screenshots/upload.png)

### 界面截图2 - 知识库构建
![知识库构建](screenshots/build.png)

### 界面截图3 - 问答交互
![问答交互](screenshots/qa.png)

## 已知问题与改进方向

- 大模型响应速度较慢，建议使用GPU加速
- 支持更多文档格式（如TXT、HTML等）
- 添加文档预览功能
- 优化向量检索算法

## License

MIT License