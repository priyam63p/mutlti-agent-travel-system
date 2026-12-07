# from tools.tavily_tool import tavily_search

# res=tavily_search("Best hotels in Kolkata")
# print(res)


from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

# res=search_flights("Plan a 7 days Japan trip from Kolkata ")
# print(res)


user_input=input("Enter travel request:")
res=run_travel_agent(user_input=user_input,thread_id="test_user")
print("\nFINAL RESPONSE:\n")
print(res["answer"])