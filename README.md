# Negotiation Prep Agent - LangChain Single Agent Project

A LangChain + OpenAI agent that helps you prepare for an upcoming negotiation, such as a salary discussion, a vendor deal or a rent renewal. You describe the situation, and the agent analyses both sides' positions, then gives you a strategy and a talking script.

## How It Works

```
Your negotiation description
        |
        v
[Tool: analyze_negotiation_position] --> both sides' goals, leverage, walk-away points
        |
        v
[Tool: write_negotiation_playbook] --> strategy + talking script
        |
        v
Final playbook returned to you
```

## Setup

```
git clone https://github.com/JD-1618/negotiation_prep_agent.git
cd negotiation_prep_agent
python -m venv .venv
.venv\Scripts\Activate          # Windows
pip install -r requirements.txt
cp .env.example .env            # then add your OPENAI_API_KEY
```

## Run

```
python negotiation_prep_agent.py
```

Example input: `I want to ask my manager for a 20% raise after 2 years in my role`

## Project Structure

```
├── negotiation_prep_agent.py   # Negotiation agent
├── email_humanizer_agent.py    # Email humanizer agent
├── requirements.txt            # Python dependencies
├── .env.example                # API key template
└── README.md                   # This file
```

## Tech Stack

- LangChain: framework for building LLM apps
- OpenAI GPT-4.1-mini: the model powering the agent
- python-dotenv: loads the API key from .env