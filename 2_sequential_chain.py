from all_models import model
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

import os
os.environ['LANGCHAIN_PROJECT']='sequential-LLM-app'

prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text \n {text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

conf = {
    'run_name': 'sequential chain', # to set run name showing on dashboard
    'tags': ['llm app', 'report grneration', 'summarization'],
    'metadata' : {'model': 'groq with fallback', 'parser': 'string output parser'}
}

result = chain.invoke({'topic': 'Unemployment in India'},config=conf)

print(result)
