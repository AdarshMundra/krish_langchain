from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain.prompts import PromptTemplate
from langchain_community.llms.huggingface_pipeline import HuggingFacePipeline
from langchain_community.llms import HuggingFaceHub
from langchain.chains import RetrievalQA
import os
os.environ['HUGGINGFACEHUB_API_TOKEN']=os.get_env("Hugging_face_API")

def read_document():
    loader = PyPDFDirectoryLoader("../sample_data/us_census")
    docs = loader.load()
    TextSplitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    documents = TextSplitter.split_documents(docs)
    return documents

def create_embeddings():
    ## Embedding Using Huggingface
    huggingface_embeddings=HuggingFaceBgeEmbeddings(
    model_name="BAAI/bge-small-en-v1.5",      #sentence-transformers/all-MiniLM-l6-v2
    model_kwargs={'device':'cpu'},
    encode_kwargs={'normalize_embeddings':True}
    )
    return huggingface_embeddings

def create_vector_db_and_retrival(documents,embeddings):
    vector_db=FAISS.from_documents(documents,embeddings)
    retriever=vector_db.as_retriever(search_type="similarity",search_kwargs={"k":3})
    return retriever

def create_prompt_template():
    prompt_template = """Use the following pieces of information to answer the user's question.
    If you don't know the answer, just say that you don't know, don't try to make up an answer.

    Context: {context}
    Question: {question}

    Only return the helpful answer below and nothing else.
    Helpful answer:
    """
    return PromptTemplate(template=prompt_template, input_variables=['context', 'question'])

# def create_llm_pipeline():
#     llm_pipeline = HuggingFacePipeline.from_model_id(model_id="Qwen/Qwen3-0.6B",
#                                                       task="text-generation",
#                                                       model_kwargs={"temperature":0.1, "max_length":500})
#     return llm_pipeline

def create_llm_pipeline():
    hf=HuggingFaceHub(
    repo_id="mistralai/Mistral-7B-v0.1",
    model_kwargs={"temperature":0.1,"max_length":500})
    return hf
def retival_QA(llm, prompt, retriever):
    chain = RetrievalQA.from_chain_type(llm=llm,
                                         chain_type='stuff',
                                         retriever=retriever,
                                         return_source_documents=True,
                                         chain_type_kwargs={'prompt': prompt})
    return chain

def main():
    documents = read_document()
    embeddings = create_embeddings()
    retriever = create_vector_db_and_retrival(documents, embeddings)
    prompt = create_prompt_template()
    llm = create_llm_pipeline()
    chain = retival_QA(llm, prompt, retriever)
    response = chain.invoke("what is the total population in the us census")
    print(response['result'])

main()