import streamlit as st
from chat import ask_pdf


st.set_page_config(
    page_title="PDF Chat Assistant",
    page_icon="📄",
    layout="wide"
)


st.title("📄 PDF Chat Assistant")
st.caption("Ask questions from your PDF using RAG")


if "messages" not in st.session_state:
    st.session_state.messages = []


with st.sidebar:
    st.header("📁 PDF Chat Assistant")

    st.write("PDF Folder:")
    st.code("data/")

    st.write("Vector DB:")
    st.code("vector_db/")

    st.info("Make sure you have already run ingest.py before chatting.")

    if st.button("🧹 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


st.subheader("💬 Chat with your PDF")


# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("Sources"):
                for source in message["sources"]:
                    st.write(source)


# User input
user_question = st.chat_input("Ask a question from your PDF...")


if user_question:
    # Add user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):
        st.markdown(user_question)

    # Assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching PDF and generating answer..."):
            try:
                answer, docs = ask_pdf(user_question)

                st.markdown(answer)

                sources = []

                for doc in docs:
                    metadata = doc.metadata

                    source = metadata.get("source", "Unknown source")
                    page = metadata.get("page", "Unknown page")

                    sources.append(f"Source: {source}, Page: {page}")

                unique_sources = list(dict.fromkeys(sources))

                if unique_sources:
                    with st.expander("Sources"):
                        for source in unique_sources:
                            st.write(source)

            except Exception as e:
                answer = f"Error: {e}"
                unique_sources = []
                st.error(answer)

    # Save assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "sources": unique_sources
        }
    )