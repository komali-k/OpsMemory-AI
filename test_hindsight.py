import os
from pathlib import Path
from dotenv import load_dotenv
from hindsight_client import Hindsight

# Load credentials
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path, override=True)

api_key = os.getenv("HINDSIGHT_API_KEY")
bank_id = os.getenv("HINDSIGHT_BANK_ID")

if not api_key or not bank_id:
    raise ValueError("API key or Bank ID is missing!")

# Connect to Hindsight Cloud
client = Hindsight(
    base_url="https://api.hindsight.ai",
    api_key=api_key
)

print("Connected to Hindsight!")

# Store our first business incident
client.retain(
    bank_id=bank_id,
    content=(
        "A courier failed to pick up 12 orders. "
        "The business contacted courier support "
        "and rescheduled the pickup."
    )
)

print("Incident stored successfully!")

# Recall the stored incident
results = client.recall(
    bank_id=bank_id,
    query="Have there been any courier pickup failures?"
)

print("\nRelevant memories:")

if results.results:
    for memory in results.results:
        print("-", memory.text)
else:
    print("No memories returned yet.")

print("\nHindsight memory test completed!")
