from tools.tavliy_tool  import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent

user_input=input("enter the query:")
res=run_travel_agent(user_input=user_input,thread_id="test_user")

# res=search_flights("plan a 7 day lucknow trip from delhi")

print(res['answer'])
# res=tavliy_search("best hotel of india")
# print(res)