import streamlit as st

st.title("Debug Test")

st.write("Step 1: UI loaded")

# Step 2: load embeddings
st.write("Loading embeddings...")
from langchain_community.embeddings import HuggingFaceEmbeddings
try:
    emb = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    st.write("Embeddings loaded")
except Exception as e:
    st.write(f"Embeddings failed: {e}")

# Step 3: load Chroma DB
st.write("Loading Chroma DB...")
from langchain_community.vectorstores import Chroma
try:
    vectordb = Chroma(persist_directory="data/chroma_test", embedding_function=emb)
    st.write("Chroma DB loaded")
except Exception as e:
    st.write(f"Chroma DB failed: {e}")

# Step 4: load ChatGroq
st.write("Loading ChatGroq...")
from langchain_groq import ChatGroq
try:
    model = ChatGroq(model="llama-3.1-8b-instant", api_key="YOUR_KEY_HERE")
    st.write("ChatGroq loaded")
except Exception as e:
    st.write(f"ChatGroq failed: {e}")
