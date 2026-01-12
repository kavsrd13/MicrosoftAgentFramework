# Exercise 4: RAG System with Azure AI Search

## Quick Start

This exercise teaches you to build a **Retrieval-Augmented Generation (RAG)** system that answers questions using your own documents.

### What You'll Learn
- Set up Azure AI Search for document indexing
- Generate embeddings with Azure OpenAI
- Build a RAG pipeline that retrieves and answers
- Create an interactive Streamlit web app

### Files in This Exercise
- **rag_app.py** - Core RAG logic (incomplete, you fill in the TODOs)
- **app.py** - Streamlit web interface (ready to use)
- **Instructions.md** - Detailed step-by-step guide
- **.env.example** - Configuration template

### Step-by-Step

1. **Setup Azure Resources** (follow Instructions.md)
   - Create Azure AI Search service
   - Deploy GPT model in Azure OpenAI
   - Deploy embedding model
   - Index your documents

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your Azure credentials
   ```

3. **Install Dependencies**
   ```bash
   pip install openai azure-search-documents python-dotenv streamlit
   ```

4. **Complete the Code**
   - Open rag_app.py
   - Find 7 TODO sections
   - Copy code from Instructions.md into each TODO
   - Save the file

5. **Test the CLI Version**
   ```bash
   python rag_app.py
   ```
   Enter a question and verify it works

6. **Run the Web App**
   ```bash
   streamlit run app.py
   ```
   Open http://localhost:8501 in your browser

### RAG Pipeline Overview

```
Your Question
    ↓
Search Your Documents (Azure AI Search)
    ↓
Get Relevant Content
    ↓
Send to AI with Context (Azure OpenAI)
    ↓
Get Grounded Answer
```

### Key Concepts

**Retrieval** - Find relevant documents
- Uses keyword search in your knowledge base
- Returns top N matching documents

**Augmentation** - Add context to prompt
- Include retrieved documents in the query
- Helps AI answer based on your data

**Generation** - Create answer with context
- AI generates response using provided context
- More accurate, fewer hallucinations

### What's Different from Just Asking AI?

| Plain AI | RAG System |
|----------|-----------|
| Relies on training data | Uses your documents |
| Can hallucinate | Grounded in sources |
| Generic answers | Specific to your knowledge base |
| No source attribution | Shows which documents were used |

### Streamlit Features

**Chat Tab**
- Ask questions
- See the AI answer
- View source documents
- Read the full retrieved context

**Analysis Tab**
- See embedding vectors
- View document similarity scores
- Visualize retrieval rankings

### Troubleshooting

Common issues and solutions are in **Instructions.md**

### Next Steps

After completing this exercise:
- Customize the system prompt
- Add metadata filtering
- Implement multi-turn conversations
- Add user feedback mechanism
- Deploy to cloud

---

**Ready to start?** Open **Instructions.md** for detailed setup and coding instructions!
