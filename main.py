from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
# from langchain.tools import tool
from langchain_core.messages import HumanMessage
# from tavily import TavilyClient
from langchain_tavily import TavilySearch

# @tool
# def search(query:str) -> str:
#     '''
#     Tool that searches over the internet for a user query
#     Args:
#         query: User query to be searched over the internet
#     Returns:
#         Search results from the internet
#     '''
#     print("Searching for query...")
#     return tavily_client.search(query=query)

# tavily_client = TavilyClient()
llm = ChatOllama(temperature=0, model="qwen3:latest", num_ctx=16384)
agent = create_agent(model=llm, tools=[TavilySearch(max_results=3)])



def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages":HumanMessage("List 3 jobs openings in Hyderabad area from LinkedIn for Senior AI engineer")})
    print(result)


if __name__ == "__main__":
    main()
