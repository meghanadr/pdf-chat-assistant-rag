from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_chroma import Chroma
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()


# Load embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")


# Load persisted vector store
vectorstore = Chroma(
    persist_directory="vector_db",
    collection_name="pdf_chat",
    embedding_function=embeddings,
)


# Create retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)


# LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


def ask_pdf(question: str):
    """
    Takes a user question, retrieves relevant PDF chunks,
    and returns answer with source documents.
    """

    # Retrieve relevant chunks
    docs = retriever.invoke(question)

    # Build context from retrieved docs
    context = "\n\n".join(
        f"Source: {doc.metadata}\n{doc.page_content}"
        for doc in docs
    )

    # Prompt messages
    messages = [
        SystemMessage(
            content=(
                "You are a helpful PDF assistant. "
                "Answer only using the provided context. "
                "If the answer is not in the context, say you don't know. "
                "Do not hallucinate. "
                "Give clear and structured answers."
            )
        ),
        HumanMessage(
            content=f"Question: {question}\n\nContext:\n{context}"
        )
    ]

    # Generate answer
    response = llm.invoke(messages)

    return response.content, docs


if __name__ == "__main__":
    question = "when is the right time to do yoga and which asana help get rid of thyroid?"

    answer, docs = ask_pdf(question)

    print("\nANSWER:\n")
    print(answer)

    print("\nRETRIEVED DOCS:\n")
    for i, doc in enumerate(docs):
        print(f"--- Result {i + 1} ---")
        print(doc.metadata)
        print(doc.page_content[:300])
        print()