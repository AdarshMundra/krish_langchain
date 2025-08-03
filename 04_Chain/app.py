from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings    
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain



load_dotenv()

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")



def load_file(path):
    loader = PyPDFLoader(path)
    docs = loader.load()
    return docs


def split_docs(documents,chunk_size=1000,chunk_overlap=20,size=None):
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size,chunk_overlap=chunk_overlap)
    if size == None:
        size = len(documents)
    docs = text_splitter.split_documents(documents)[:size]
    return docs

def create_embeddings():
    llm = OpenAIEmbeddings()
    return llm

def create_vector_db(documents,llm,size=None):
    if size == None:
        size = len(documents)
    db=FAISS.from_documents(documents[:size],llm)
    return db

def create_prompt():
    template = """
    Answer the following question based only on the provided context. 
    Think step by step before providing a detailed answer. 
    I will tip you $1000 if the user finds the answer helpful. 
    <context>
    {context}
    </context>
    Question: {input}"""
    prompt = ChatPromptTemplate.from_template(template)
    return prompt

def model():
    llm = ChatOpenAI(model="gpt-3.5-turbo")
    return llm

def call_create_stuff_documents_chain(llm, prompt):
    document_chain=create_stuff_documents_chain(llm,prompt)
    return document_chain

def call_create_retrieval_chain(db, document_chain):
    retriever=db.as_retriever()
    retriever_chain = create_retrieval_chain(retriever, document_chain)
    return retriever_chain














def main():
    docs = load_file("../sample_data/attention.pdf")
    docs = split_docs(docs)
    embedding = create_embeddings()
    db = create_vector_db(docs, embedding, size=30)
    # query="An attention function can be described as mapping a query "
    # result=db.similarity_search(query)
    # print(result[0].page_content)
    prompt = create_prompt()
    llm=model()
    document_chain=call_create_stuff_documents_chain(llm, prompt)
    retrieval_chain = call_create_retrieval_chain(db, document_chain)
    response=retrieval_chain.invoke({"input":"Scaled Dot-Product Attention"})
    print(response['answer'])
main()