"""
RAG Streamlit App - Interactive Interface for RAG System
"""

import streamlit as st
import os
from dotenv import load_dotenv
import numpy as np

# Load environment variables
load_dotenv()

# Import RAG functions
from rag_app import run_rag_pipeline, embed_text, EMBEDDING_MODEL_DEPLOYMENT

# Page configuration
st.set_page_config(
    page_title="RAG System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("🤖 RAG System")
st.markdown("**Retrieval-Augmented Generation using Azure AI Search & OpenAI**")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Model settings
    st.subheader("Model Settings")
    top_k = st.slider("Number of documents to retrieve", 1, 10, 5)
    temperature = st.slider("Response temperature", 0.0, 1.0, 0.0, 0.1)
    
    # Information
    st.subheader("📋 About")
    st.info("""
    This RAG system combines:
    - **Azure AI Search** for document retrieval
    - **Azure OpenAI** for answer generation
    - **Embeddings** for semantic search
    """)

# Main content
tabs = st.tabs(["💬 Chat", "🔍 Analysis"])

# Tab 1: Chat Interface
with tabs[0]:
    col1, col2 = st.columns([3, 1])
    
    with col1:
        user_query = st.text_input(
            "Ask a question:",
            placeholder="What would you like to know?",
            label_visibility="collapsed"
        )
    
    with col2:
        search_button = st.button("🔍 Search", use_container_width=True)
    
    if search_button and user_query:
        with st.spinner("🔄 Processing your query..."):
            try:
                # Run RAG pipeline
                answer, documents = run_rag_pipeline(user_query)
                
                # Display answer
                st.markdown("### 📝 Answer")
                st.markdown(answer)
                
                # Display sources
                st.markdown("### 📚 Sources Used")
                
                cols = st.columns(len(documents) if documents else 1)
                for i, doc in enumerate(documents):
                    with cols[i]:
                        st.info(f"📄 {doc['source']}")
                
                # Display context
                with st.expander("📋 Retrieved Context"):
                    for i, doc in enumerate(documents, 1):
                        st.markdown(f"**Document {i}: {doc['source']}**")
                        st.text_area(
                            f"Content",
                            value=doc['content'][:500] + "..." if len(doc['content']) > 500 else doc['content'],
                            height=150,
                            disabled=True,
                            label_visibility="collapsed"
                        )
                        st.divider()
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Tab 2: Analysis
with tabs[1]:
    st.markdown("### 🔬 Query Analysis")
    
    analysis_query = st.text_input(
        "Enter a query to analyze:",
        placeholder="What would you like to analyze?",
        label_visibility="collapsed",
        key="analysis_query"
    )
    
    if st.button("📊 Analyze", use_container_width=True):
        if analysis_query:
            with st.spinner("🔄 Analyzing..."):
                try:
                    # Get embeddings
                    query_embedding = embed_text(analysis_query)
                    
                    # Display embedding info
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Embedding Dimensions", len(query_embedding))
                    
                    with col2:
                        st.metric("Min Value", f"{min(query_embedding):.4f}")
                    
                    with col3:
                        st.metric("Max Value", f"{max(query_embedding):.4f}")
                    
                    # Display first 10 values
                    st.markdown("**First 10 Embedding Values:**")
                    embedding_df = {
                        "Index": list(range(10)),
                        "Value": [f"{val:.6f}" for val in query_embedding[:10]]
                    }
                    st.dataframe(embedding_df, use_container_width=True)
                    
                    st.divider()
                    
                    # Retrieve and analyze documents
                    st.markdown("### 📚 Retrieved Documents Analysis")
                    
                    from rag_app import retrieve_documents
                    documents = retrieve_documents(analysis_query, top_k=5)
                    
                    # Calculate similarities
                    doc_similarities = []
                    for doc in documents:
                        doc_embedding = embed_text(doc['content'][:1000])
                        similarity = np.dot(query_embedding, doc_embedding) / (
                            np.linalg.norm(query_embedding) * np.linalg.norm(doc_embedding)
                        )
                        doc_similarities.append((doc['source'], similarity))
                    
                    # Sort by similarity
                    doc_similarities.sort(key=lambda x: x[1], reverse=True)
                    
                    # Display as table
                    similarity_data = {
                        "Rank": list(range(1, len(doc_similarities) + 1)),
                        "Document": [item[0] for item in doc_similarities],
                        "Similarity Score": [f"{item[1]:.4f}" for item in doc_similarities]
                    }
                    
                    st.dataframe(similarity_data, use_container_width=True)
                    
                    # Visualize similarities
                    import matplotlib.pyplot as plt
                    
                    fig, ax = plt.subplots(figsize=(10, 6))
                    sources = [item[0][:30] for item in doc_similarities]
                    scores = [item[1] for item in doc_similarities]
                    
                    bars = ax.barh(sources, scores, color='#1f77b4')
                    ax.set_xlabel('Similarity Score')
                    ax.set_title('Document Similarity Scores')
                    ax.set_xlim(0, 1)
                    
                    # Add value labels on bars
                    for i, bar in enumerate(bars):
                        ax.text(bar.get_width(), bar.get_y() + bar.get_height()/2, 
                               f'{scores[i]:.4f}', ha='left', va='center', fontweight='bold')
                    
                    st.pyplot(fig)
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
        else:
            st.warning("⚠️ Please enter a query to analyze")

# Footer
st.divider()
st.markdown("""
    ---
    **Exercise 4: RAG System with Azure AI Search**
    
    This application demonstrates a complete RAG pipeline combining document retrieval with generative AI.
    """)
