from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-oss-120b:free",
    api_key=os.getenv("MEWBEMONK"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.3,
    max_tokens=300
)