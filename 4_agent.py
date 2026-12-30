import os

from all_models import model as llm
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic.hub import pull
from dotenv import load_dotenv

load_dotenv()

search_tool = DuckDuckGoSearchRun()

@tool
def get_weather_data(city: str) -> str:
  """
  This function fetches the current weather data for a given city
  """
  api_key = os.getenv("WEATHERSTACK_API_KEY")
  if not api_key:
    raise ValueError("Set WEATHERSTACK_API_KEY in .env to use the weather tool.")

  response = requests.get(
      "https://api.apilayer.net/weatherstack/current",
      params={"access_key": api_key, "query": city},
      timeout=15,
  )
  response.raise_for_status()

  return str(response.json())

# Step 2: Pull the ReAct prompt from LangChain Hub
prompt = pull("hwchase17/react")  # pulls the standard ReAct agent prompt

# Step 3: Create the ReAct agent manually with the pulled prompt
agent = create_react_agent(
    llm=llm,
    tools=[search_tool, get_weather_data],
    prompt=prompt
)

# Step 4: Wrap it with AgentExecutor
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool, get_weather_data],
    verbose=True,
    max_iterations=5
)

# What is the release date of Dhadak 2?
# What is the current temp of gurgaon
# Identify the birthplace city of Kalpana Chawla (search) and give its current temperature.

# Step 5: Invoke
response = agent_executor.invoke({"input": "What is the current temp of gurgaon"})
print(response)

print(response['output'])