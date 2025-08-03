# from fastapi import FastAPI
# from langchain.prompts import ChatPromptTemplate
# from langchain_community.chat_models import ChatOpenAI

# from langchain_community.llms import Ollama
# from langserve import add_routes
# import os
# import uvicorn

# from dotenv import load_dotenv

# load_dotenv()

# os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")

# app = FastAPI(
#     title='Langchain Server',
#     version='1.0',
#     description='A simple API server using Langchain'
# )

# # add_routes(
# #     app,
# #     ChatOpenAI(),
# #     path="/openai"
# # )

# model = ChatOpenAI()
# llm = Ollama(model="llama3.2")

# prompt1 = ChatPromptTemplate.from_template("what is the capital of {country}?")
# prompt2 = ChatPromptTemplate.from_template("what is the currency of {country}?")
# add_routes(
#     app,
#     prompt1|model,
#     path="/capital"
# )

# add_routes(
#     app,
#     prompt2|llm,
#     path="/currency"
# )

# if __name__ == "__main__":
#     uvicorn.run(app, host="localhost", port=8000)

#!/usr/bin/env python
from fastapi import FastAPI
from langchain.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOpenAI
from langserve import add_routes

app = FastAPI(
    title="LangChain Server",
    version="1.0",
    description="A simple api server using Langchain's Runnable interfaces",
)

add_routes(
    app,
    ChatOpenAI(model="gpt-3.5-turbo-0125"),
    path="/openai",
)

# add_routes(
#     app,
#     ChatAnthropic(model="claude-3-haiku-20240307"),
#     path="/anthropic",
# )

model = ChatOpenAI(model="gpt-3.5-turbo-0125")
prompt = ChatPromptTemplate.from_template("tell me a joke about {topic}")
add_routes(
    app,
    prompt | model,
    path="/joke",
)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="localhost", port=8000)