from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini"
)

response = llm.invoke(
    "Explain LangGraph in one sentence."
)

print(response.content)