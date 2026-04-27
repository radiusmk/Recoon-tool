import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    VIRUSTOTAL_API_KEY = os.getenv("VIRUSTOTAL_API_KEY")
    GREYNOISE_API_KEY = os.getenv("GREYNOISE_API_KEY")
