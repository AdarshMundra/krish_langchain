from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain.chains import RetrievalQA
from langchain import hub
from langchain_objectbox.vectorstores import ObjectBox ##vector Database
from langchain_openai import OpenAIEmbeddings,ChatOpenAI


load_dotenv()
import os
os.environ['OPENAI_API_KEY']=os.getenv("OPENAI_API_KEY")


loader = WebBaseLoader("https://docs.smith.langchain.com/user_guide")
data = loader.load()



text_splitter = RecursiveCharacterTextSplitter()
documents = text_splitter.split_documents(data)

vector = ObjectBox.from_documents(documents, OpenAIEmbeddings(), embedding_dimensions=768)

llm = ChatOpenAI(model="gpt-4o") ## Calling Gpt-4o
prompt = hub.pull("rlm/rag-prompt")

qa_chain = RetrievalQA.from_chain_type(
        llm,
        retriever=vector.as_retriever(),
        chain_type_kwargs={"prompt": prompt}
    )

# question = "Explain what is langsmith"
# result = qa_chain({"query": question})
question = "Explain Monitoring and A/B Testing in langsmith"
result = qa_chain({"query": question })
print(result["result"])
