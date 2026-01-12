# Exercise 4: RAG System with Azure AI Search

This exercise teaches you how to build a **Retrieval-Augmented Generation (RAG)** system that combines document retrieval with generative AI.

## Overview

A RAG system works in three steps:
1. **Retrieve** - Find relevant documents from a knowledge base
2. **Augment** - Add retrieved context to the user query
3. **Generate** - Use AI to answer based on the context

## Prerequisites

### 1. Install Required Packages

```bash
pip install openai azure-search-documents azure-identity python-dotenv streamlit
```

### 2. Set Up Azure Resources

You'll need the following Azure services:

#### a. Create Azure AI Foundry Project

1. Go to [Azure AI Foundry](https://ai.azure.com)
2. Click **"+ New project"**
3. Enter project name (e.g., `rag-exercise-project`)
4. Select your Azure subscription
5. Create or select a resource group
6. Click **"Create"**
7. Wait for the project to be created and loaded

#### b. Deploy GPT-4.1 Model in Foundry

1. In your Foundry project, go to **"Deployments"** (left sidebar)
2. Click **"+ Create deployment"**
3. Select **"Deploy base model"**
4. Search for and select **"GPT-4"** or **"GPT-4 Turbo"**
5. Configure:
   - **Deployment name**: `gpt-4.1` (or similar)
   - **Model version**: Select latest available
   - **Deployment capacity**: Start with small capacity
6. Click **"Deploy"**
7. Wait for deployment to complete (this may take a few minutes)
8. Copy the **Deployment name** (you'll need this in `.env`)
9. Go to **"Project settings"** → **"Endpoints"** and copy:
   - **Endpoint URL** (e.g., `https://your-resource.openai.azure.com/`)
   - **API Key** (from "Keys" section)

#### c. Deploy Text Embedding Model in Foundry

1. In **"Deployments"**, click **"+ Create deployment"** again
2. Select **"Deploy base model"**
3. Search for **"text-embedding-ada-002"**
4. Configure:
   - **Deployment name**: `text-embedding-ada-002`
   - **Model version**: Select latest
   - **Deployment capacity**: Small capacity is fine
5. Click **"Deploy"**
6. Copy the **Deployment name**

#### d. Azure Storage Account (for document storage)
- Create a storage account
- Create a blob container named `documents`
- Upload your PDF files or documents

#### e. Azure AI Search (for indexing)
- Create an Azure AI Search service
- Create an index with:
  - `content` field (string, searchable)
  - `metadata_storage_name` field (string, retrievable)
- Use the built-in indexer to index documents from blob storage


### 3. Configure Environment Variables

Create a `.env` file in this directory:

```
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_KEY=your_api_key_here
AZURE_OPENAI_API_VERSION=2024-12-01-preview

CHAT_MODEL_DEPLOYMENT=gpt-4.1
EMBEDDING_MODEL_DEPLOYMENT=text-embedding-ada-002

SEARCH_ENDPOINT=https://your-search-service.search.windows.net
SEARCH_KEY=your_search_key_here
SEARCH_INDEX=your_index_name

CONTENT_FIELD=content
```

## Exercise Tasks

Complete the following TODO items in `rag_app.py`:

### TODO 1: Load Configuration
**Objective**: Read environment variables for Azure credentials

**Code to add**:
```python
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
CHAT_MODEL_DEPLOYMENT = os.getenv("CHAT_MODEL_DEPLOYMENT")
EMBEDDING_MODEL_DEPLOYMENT = os.getenv("EMBEDDING_MODEL_DEPLOYMENT")
SEARCH_ENDPOINT = os.getenv("SEARCH_ENDPOINT")
SEARCH_KEY = os.getenv("SEARCH_KEY")
SEARCH_INDEX = os.getenv("SEARCH_INDEX")
CONTENT_FIELD = os.getenv("CONTENT_FIELD", "content")
```

### TODO 2: Initialize Azure OpenAI Client
**Objective**: Create a client to communicate with Azure OpenAI

**Code to add**:
```python
from openai import AzureOpenAI

openai_client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_KEY,
    api_version=AZURE_OPENAI_API_VERSION
)
```

### TODO 3: Create Embedding Function
**Objective**: Generate vector embeddings for text

**Code to add**:
```python
def embed_text(text: str):
    """Generate embeddings for text using Azure OpenAI."""
    response = openai_client.embeddings.create(
        model=EMBEDDING_MODEL_DEPLOYMENT,
        input=text
    )
    return response.data[0].embedding
```

### TODO 4: Initialize Azure AI Search Client
**Objective**: Connect to your search index

**Code to add**:
```python
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

search_client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=SEARCH_INDEX,
    credential=AzureKeyCredential(SEARCH_KEY)
)
```

### TODO 5: Create Document Retrieval Function
**Objective**: Search and retrieve relevant documents

**Code to add**:
```python
def retrieve_documents(query_text: str, top_k: int = 5) -> list:
    """Retrieve relevant documents from Azure AI Search."""
    results = search_client.search(
        search_text=query_text,
        top=top_k,
        select=[CONTENT_FIELD, "metadata_storage_name"]
    )
    
    documents = []
    for result in results:
        documents.append({
            "content": result.get(CONTENT_FIELD, ""),
            "source": result.get("metadata_storage_name", "Unknown")
        })
    
    return documents
```

### TODO 6: Create RAG Response Function
**Objective**: Generate answers using retrieved context

**Code to add**:
```python
def get_rag_response(question: str, context: str) -> str:
    """Generate answer using retrieved context."""
    prompt = f"""Use ONLY the context below to answer the question.
If the answer is not found in the context, say 'I don't know'.

Context:
{context}

Question:
{question}
"""
    
    response = openai_client.chat.completions.create(
        model=CHAT_MODEL_DEPLOYMENT,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant that answers questions based on provided documents."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )
    
    return response.choices[0].message.content
```

### TODO 7: Create Main RAG Pipeline
**Objective**: Orchestrate the complete RAG flow

**Code to add**:
```python
def run_rag_pipeline(question: str) -> tuple:
    """Run the complete RAG pipeline."""
    # Retrieve documents
    documents = retrieve_documents(question, top_k=5)
    
    # Combine context
    context = "\n\n".join([doc["content"] for doc in documents])
    
    # Generate answer
    answer = get_rag_response(question, context)
    
    return answer, documents
```

## Running the Application

### 1. Command-Line Version
```bash
python rag_app.py
```

Enter your question when prompted, and the system will:
- Retrieve relevant documents
- Display the sources used
- Show the AI-generated answer

### 2. Streamlit Web App
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501` to access the interactive interface with:
- **Chat Tab**: Ask questions and get answers
- **Analysis Tab**: Analyze embeddings and document similarity scores

## How RAG Works

```
User Query
    ↓
[Embedding] → Vector representation
    ↓
[Azure AI Search] → Find similar documents
    ↓
[Retrieved Docs] → Extract relevant content
    ↓
[Context + Query] → Combine for LLM
    ↓
[Azure OpenAI] → Generate answer based on context
    ↓
Final Answer
```

## Key Concepts

### 1. Embeddings
- Convert text to numerical vectors
- Enable semantic (meaning-based) search
- Allow similarity comparison

### 2. Retrieval
- Query your knowledge base
- Find most relevant documents
- Support both keyword and semantic search

### 3. Augmentation
- Add retrieved context to user query
- Provide LLM with source material
- Ground answers in your documents

### 4. Generation
- LLM generates answer using context
- More accurate than pure generation
- Reduces hallucinations

## Troubleshooting

### Issue: "Unknown field 'contentVector' in vector field list"
**Solution**: Your index doesn't have vector embeddings. Use keyword search instead of vector search in the `retrieve_documents` function.

### Issue: "The vector query's 'kind' parameter is not set"
**Solution**: Use `VectorizedQuery` class properly or use keyword search if your index doesn't support vectors.

### Issue: Environment variables not loading
**Solution**: Make sure `.env` file is in the same directory as the script and has correct variable names.

### Issue: Search returns no results
**Solution**: 
- Check if documents are indexed in Azure AI Search
- Verify the CONTENT_FIELD name matches your index schema
- Try a simpler search query

## Learning Outcomes

By completing this exercise, you'll understand:
- ✅ How to set up Azure services for RAG
- ✅ How embeddings work for semantic search
- ✅ How to retrieve documents from a knowledge base
- ✅ How to augment queries with context
- ✅ How to generate grounded answers with LLMs
- ✅ How to build interactive Streamlit apps

## Next Steps

- Experiment with different retrieval strategies
- Add filtering to retrieve_documents (e.g., by date or category)
- Implement multi-turn conversations
- Add citation/source tracking
- Build a feedback mechanism to improve results
- Explore semantic search vs. keyword search trade-offs

## Resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Azure AI Search Documentation](https://learn.microsoft.com/en-us/azure/search/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Microsoft Agent Framework RAG Guide](https://learn.microsoft.com/en-us/agent-framework/user-guide/agents/agent-rag)
