from tools.tavily_tool import tavily_search
from backend import run_travel_agent
# res=tavily_search("Best hotel in Bengaluru")

# print(res)
res=run_travel_agent("build a travel plan from delhi to kashmir for 10 days")
print(res)