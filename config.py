import os
from dotenv import load_dotenv

load_dotenv() # This loads the variables from the .env file

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
VECTOR_DB_PATH = "data/db"
