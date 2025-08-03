import os
from dotenv import load_dotenv
from langchain import hub
from langchain_openai import ChatOpenAI,OpenAIEmbeddings

from langchain_community.tools import WikipediaQueryRun,ArxivQueryRun
from langchain_community.utilities import WikipediaAPIWrapper,ArxivAPIWrapper


from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.tools.retriever import create_retriever_tool

from langchain.agents import create_openai_tools_agent,AgentExecutor


load_dotenv()
os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")


def Wiki_wrapper():
    api_wrapper=WikipediaAPIWrapper(top_k_results=1,doc_content_chars_max=200)
    wiki=WikipediaQueryRun(api_wrapper=api_wrapper)
    return wiki

def Arxiv_wrapper():
    arxiv_wrapper=ArxivAPIWrapper(top_k_results=1,doc_content_chars_max=200)
    arxiv=ArxivQueryRun(api_wrapper=arxiv_wrapper)
    return arxiv

def custome_wrapper(url):
    loader=WebBaseLoader(url)
    docs=loader.load()
    documents=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200).split_documents(docs)
    vectordb=FAISS.from_documents(documents,OpenAIEmbeddings())
    retriever=vectordb.as_retriever()
    return retriever

def retriever_tool(url):
    retriever=custome_wrapper(url)
    retriever_tool=create_retriever_tool(retriever, "search", "search the given url for the given query")
    return retriever_tool


def tools_creation(*tools):
    tools_list = [*tools]
    return tools_list

def prompt_creation():
    prompt = hub.pull("hwchase17/openai-functions-agent")
    return prompt

def Create_tools_agent(llm,tools,prompt):
    return create_openai_tools_agent(llm, tools, prompt)

def Agent_executor(agent, tools):
    return AgentExecutor(agent=agent,tools=tools,verbose=True)


def main():
    wili = Wiki_wrapper()
    arxiv = Arxiv_wrapper()
    url = input("Enter the custom url or 0 -> ")
    if url != "0":
        custom = retriever_tool(url)
        tools = tools_creation(wili, arxiv, custom)
    else:
        tools = tools_creation(wili, arxiv)
    prompt = prompt_creation()
    llm = ChatOpenAI(model="gpt-3.5-turbo-0125", temperature=0)
    agent = Create_tools_agent(llm, tools, prompt)
    agent_executor = Agent_executor(agent, tools)
    k = 1
    while k !=0:
        question = input("Enter the question -> ")
        response = agent_executor.invoke({"input":question})
        output = response["output"]
        print(output)
        k = int(input("Enter 0 to exit -> "))
    pass

main()