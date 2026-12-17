# 🧠 OpsMemory AI

### A smart business assistant that learns from past experiences using Hindsight AI.

## About the Project

OpsMemory AI is a project designed to help small businesses manage their day-to-day problems more easily.

Businesses often face issues like delivery delays, missed pickups, inventory shortages, and supplier problems. Sometimes, similar problems happen again, and finding out how they were handled previously can take time.

To make this easier, I built OpsMemory AI. It allows users to record business incidents, remember previous experiences, and find similar incidents whenever a new problem occurs.

## Features

- **Incident Logging:** Users can record business problems and the actions taken to solve them.
- **Incident History:** View previously recorded incidents in one place.
- **Hindsight Memory:** Stores past incidents and helps retrieve relevant information when needed.
- **Similar Incident Search:** Finds previous incidents related to the current problem.
- **Suggested Next Steps:** Provides simple suggestions based on previously recorded incidents.
- **Dashboard:** Displays incident details and basic statistics in an easy-to-understand format.

## Technologies Used

- Python
- Streamlit
- Hindsight AI
- SQLite
- Pandas

## How It Works

1. The user enters a business incident through the dashboard.
2. The incident is saved in the SQLite database.
3. The same incident is stored in Hindsight's memory system.
4. When the user searches for a problem, Hindsight retrieves related past incidents.
5. OpsMemory AI displays those memories and provides suggestions based on previous experiences.

## Example

Imagine a business facing a courier pickup problem.

The business records the issue and mentions that it contacted courier support and arranged another pickup.

If a similar problem happens again, OpsMemory AI can retrieve the previous incident and show how the business handled it earlier.

This helps users learn from past experiences instead of starting from scratch every time.

## Why I Built This Project

I wanted to build something useful for small businesses that face everyday operational problems. My goal is to show how AI memory can help applications remember previous experiences and use them when similar situations occur.

## Expected Impact

OpsMemory AI aims to save time, make previous business experiences easier to access, and help small businesses make better decisions.

## Project Status

Working prototype – currently under development.

## Security Note

Hindsight API credentials are stored in a local `.env` file. Private credentials should never be uploaded to GitHub.