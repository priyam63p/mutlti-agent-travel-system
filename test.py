# from tools.tavily_tool import tavily_search

# res=tavily_search("Best hotels in Kolkata")
# print(res)


# from tools.tavily_tool import tavily_search
# from tools.flight_tool import search_flights
# from backend import run_travel_agent

# res=search_flights("Plan a 7 days Japan trip from Kolkata ")
# print(res)


# user_input=input("Enter travel request:")
# res=run_travel_agent(user_input=user_input,thread_id="test_user")
# print("\nFINAL RESPONSE:\n")
# print(res["answer"])









import asyncio
from mcp_client import get_all_tools
# from mcp_client_test import get_all_tools, tavily_mcp_search
# from mcp_client import get_all_tools



if __name__ == "__main__":
    # asyncio.run(get_all_tools())
    # query="Latest news about AI"
    # asyncio.run(tavily_mcp_search(query))
    asyncio.run(get_all_tools( ))
