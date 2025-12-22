import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
load_dotenv()




llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", max_retries=0)
tools = [TavilySearch()]
agent = create_agent(llm, tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="Search for 3 job postings for an ai engineer using langchain in any  metropolitan city in India in Linkedin and list their details.")})
    print(result)

if __name__ == "__main__":
    main()
    
