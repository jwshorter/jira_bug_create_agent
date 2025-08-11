# config.py
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

JIRA_SERVER = os.getenv("JIRA_SERVER")
JIRA_USER_EMAIL = os.getenv("JIRA_USER_EMAIL")
JIRA_API_KEY = os.getenv("JIRA_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID")
GCP_PUBSUB_SUBSCRIPTION_ID = os.getenv("GCP_PUBSUB_SUBSCRIPTION_ID")