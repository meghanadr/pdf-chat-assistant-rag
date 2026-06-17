from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("data/sample.pdf")

docs = loader.load()

print(f"Total Pages: {len(docs)}")

print("\nMetadata:")
print(docs[0].metadata)

print("\nPage Content:")
print(docs[0].page_content[:500])