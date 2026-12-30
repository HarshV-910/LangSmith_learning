from dotenv import load_dotenv
from all_models import model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Simple one-line prompt
prompt = PromptTemplate.from_template("{question}")

parser = StrOutputParser()

# Chain: prompt → model → parser
chain = prompt | model | parser

# Run it
result = chain.invoke({"question": "What is the capital of Peru?"})
print(result)


# no need to add any code for langsmith. we have added langsmith endpoint and api in our .env file 
# so langsmith will automatically fetch this runs with trace and project and we can see on that langsmith webpage.