"""
Exercise 4: RAG System with Azure AI Search
Build a Retrieval-Augmented Generation system using Azure AI Search and Azure OpenAI.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# TODO 1: Load configuration from environment variables
# Hint: Use os.getenv() to retrieve:
# - AZURE_OPENAI_ENDPOINT
# - AZURE_OPENAI_KEY
# - AZURE_OPENAI_API_VERSION
# - CHAT_MODEL_DEPLOYMENT
# - EMBEDDING_MODEL_DEPLOYMENT
# - SEARCH_ENDPOINT
# - SEARCH_KEY
# - SEARCH_INDEX
# - CONTENT_FIELD (default: "content")
# 
# Replace the pass statement below with your code


AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
CHAT_MODEL_DEPLOYMENT = os.getenv("CHAT_MODEL_DEPLOYMENT")
EMBEDDING_MODEL_DEPLOYMENT = os.getenv("EMBEDDING_MODEL_DEPLOYMENT")
SEARCH_ENDPOINT = os.getenv("SEARCH_ENDPOINT")
SEARCH_KEY = os.getenv("SEARCH_KEY")
SEARCH_INDEX = os.getenv("SEARCH_INDEX")
CONTENT_FIELD = os.getenv("CONTENT_FIELD", "content")

# TODO 2: Initialize Azure OpenAI client
# Hint: Import AzureOpenAI and create a client with:
# - azure_endpoint=AZURE_OPENAI_ENDPOINT
# - api_key=AZURE_OPENAI_KEY
# - api_version=AZURE_OPENAI_API_VERSION
#
# Replace pass with your code


from openai import AzureOpenAI

openai_client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_KEY,
    api_version=AZURE_OPENAI_API_VERSION
)


# TODO 3: Create embedding function
# Hint: Use openai_client.embeddings.create() with:
# - model=EMBEDDING_MODEL_DEPLOYMENT
# - input=text
# Return response.data[0].embedding
#
# Replace pass with your code


def embed_text(text: str):
    """Generate embeddings for text using Azure OpenAI."""
    response = openai_client.embeddings.create(
        model=EMBEDDING_MODEL_DEPLOYMENT,
        input=text
    )
    return response.data[0].embedding


# TODO 4: Initialize Azure AI Search client
# Hint: Import SearchClient from azure.search.documents
# Create client with:
# - endpoint=SEARCH_ENDPOINT
# - index_name=SEARCH_INDEX
# - credential=AzureKeyCredential(SEARCH_KEY)
#
# Replace pass with your code


from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential

search_client = SearchClient(
    endpoint=SEARCH_ENDPOINT,
    index_name=SEARCH_INDEX,
    credential=AzureKeyCredential(SEARCH_KEY)
)


# TODO 5: Create document retrieval function
# Hint: Use search_client.search() with:
# - search_text=query_text
# - top=top_k
# - select=[CONTENT_FIELD, "metadata_storage_name"]
# Extract and return content and source from results
#
# Replace pass with your code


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


# TODO 6: Create RAG response function
# Hint: Combine retrieved documents and user query
# Use openai_client.chat.completions.create() with:
# - model=CHAT_MODEL_DEPLOYMENT
# - messages with system prompt and user query+context
# - temperature=0 (for consistent answers)
# Return response.choices[0].message.content
#
# Replace pass with your code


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


# TODO 7: Create main RAG pipeline function
# Hint: Orchestrate the full flow:
# 1. Retrieve relevant documents from search_client
# 2. Combine document contents into context
# 3. Generate response using get_rag_response()
# 4. Return answer and documents used
#
# Replace pass with your code


def run_rag_pipeline(question: str) -> tuple:
    """Run the complete RAG pipeline."""
    # Retrieve documents
    documents = retrieve_documents(question, top_k=5)
    
    # Combine context
    context = "\n\n".join([doc["content"] for doc in documents])
    
    # Generate answer
    answer = get_rag_response(question, context)
    
    return answer, documents


# Main execution
if __name__ == "__main__":
    # Example usage
    user_query = input("Enter your question: ")
    
    print("\n" + "=" * 80)
    print("Retrieving relevant documents...")
    print("=" * 80)
    
    answer, documents = run_rag_pipeline(user_query)
    
    print("\n" + "=" * 80)
    print("Sources Used:")
    print("=" * 80)
    for i, doc in enumerate(documents, 1):
        print(f"{i}. {doc['source']}")
    
    print("\n" + "=" * 80)
    print("Answer:")
    print("=" * 80)
    print(answer)
