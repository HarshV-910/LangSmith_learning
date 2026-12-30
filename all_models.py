import os
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

# ------------------------------------ LLM models ----------------------------------------------------
# Groq Models
primary = ChatGroq(model="openai/gpt-oss-20b",max_retries=0,timeout=15)
base1 = ChatGroq(model="openai/gpt-oss-120b",max_retries=0,timeout=15)
base2 = ChatGroq(model="qwen/qwen3.8-27b",max_retries=0,timeout=15)

# Cloudflare
base3 = ChatOpenAI(model="@cf/meta/llama-3.1-8b-instruct",api_key=os.getenv("CLOUDFLARE_API_TOKEN"),base_url=f"https://api.cloudflare.com/client/v4/accounts/{os.getenv('CLOUDFLARE_ACCOUNT_ID')}/ai/v1",max_retries=0,timeout=15)

# OpenRouter
base4 = ChatOpenAI(model="openrouter/free",api_key=os.getenv("OPENROUTER_API_KEY"),base_url="https://openrouter.ai/api/v1",max_retries=0,timeout=15)

# Gemini
base5 = ChatGoogleGenerativeAI(model="gemini-4-hydrogen", max_retries=0,timeout=15)
base6 = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",max_retries=0,timeout=15)

# Final Model
model = primary.with_fallbacks([base1,base2,base3,base4,base5,base6])


# ------------------------------------ Embedding models ----------------------------------------------------
# cloudeflare
# cloudeflare embedding models comparison for vector dimensions:
# Small - 384 dimensions - "@cf/baai/bge-small-en-v1.5"
# Base - 768 dimensions - "@cf/baai/bge-base-en-v1.5"
# Large - 1024 dimensions - "@cf/baai/bge-large-en-v1.5"
# Multilingual - 1024 dimensions - "@cf/baai/bge-m3"

emb1 = OpenAIEmbeddings(
    model="@cf/baai/bge-small-en-v1.5",
    api_key=os.getenv("CLOUDFLARE_API_TOKEN"),
    base_url=f"https://api.cloudflare.com/client/v4/accounts/{os.getenv('CLOUDFLARE_ACCOUNT_ID')}/ai/v1",
    check_embedding_ctx_length=False,
    max_retries=1,
    request_timeout=15
)

# openrouter:
# "nvidia/nemotron-3.5-embed-8b:free"
# "nvidia/nemotron-3-embed-1b:free"

emb2 = OpenAIEmbeddings(
    model="nvidia/nemotron-3.5-embed-1b:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    check_embedding_ctx_length=False,
    max_retries=1,
    request_timeout=15
)

# gemini
emb3 = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")