# from tools.tavily_tool import tavily_search

# res=tavily_search("Best hotels in Kolkata")
# print(res)


from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

res=search_flights("Plan a 7 days Japan trip from Kolkata ")
print(res)