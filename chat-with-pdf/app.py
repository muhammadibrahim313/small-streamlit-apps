import os
import tempfile
from pathlib import Path

import streamlit as st
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.cohere import CohereEmbedding
from llama_index.llms.cohere import Cohere
from llama_index.postprocessor.cohere_rerank import CohereRerank

MODEL = os.getenv("COHERE_MODEL", "command-a-03-2025")

st.set_page_config(page_title="Chat with a PDF", page_icon="📄")
st.title("Chat with a PDF")
st.write("Upload one or more PDFs and ask a question. The answer is built from your files, and you see where it comes from.")

key = os.getenv("COHERE_API_KEY") or st.sidebar.text_input("Your Cohere key", type="password", help="Free at dashboard.cohere.com/api-keys")


@st.cache_resource(show_spinner="Reading your files", max_entries=3)
def build_engine(files, key):
    """Reads the PDFs once. The same files are not read again for the next question."""
    with tempfile.TemporaryDirectory() as folder:
        for i, (name, data) in enumerate(files):
            Path(folder, f"{i}-{Path(name).name}").write_bytes(data)
        documents = SimpleDirectoryReader(folder, required_exts=[".pdf"]).load_data()
    index = VectorStoreIndex.from_documents(documents, embed_model=CohereEmbedding(api_key=key, model_name="embed-english-v3.0"))
    return index.as_query_engine(llm=Cohere(api_key=key, model=MODEL), similarity_top_k=8, node_postprocessors=[CohereRerank(api_key=key, top_n=3)])


files = st.file_uploader("Your PDFs", type="pdf", accept_multiple_files=True)
question = st.text_input("Your question")

if not key:
    st.info("Please enter your Cohere key on the left.")
elif files and question:
    try:
        answer = build_engine(tuple((f.name, f.getvalue()) for f in files), key).query(question)
    except Exception as error:
        st.error(f"This did not work: {error}")
    else:
        st.write(str(answer))
        with st.expander("Where this comes from"):
            for node in answer.source_nodes:
                st.caption(f"Page {node.metadata.get('page_label', '?')}")
                st.write(node.get_content()[:400])
st.sidebar.caption("Made by [Muhammad Ibrahim Qasmi](https://ibrahimqasmi.com)")
