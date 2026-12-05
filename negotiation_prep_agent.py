"""Negotiation Prep Agent: analyses both sides of an upcoming negotiation
(salary, vendor deal, rent renewal), then writes a playbook with exact phrases.
Built with LangChain + OpenAI. Runs two steps in order: analyze, then playbook.

Setup: pip install -r requirements.txt, copy .env.example to .env, add your key.
Run:   python negotiation_prep_agent.py
"""

import logging
import os
import sys

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

# ----------------------------------------------------------------------
# Setup
# ----------------------------------------------------------------------

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("negotiation_prep")

load_dotenv()
if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY").startswith("sk-your"):
    logger.error("OPENAI_API_KEY not set. Copy .env.example to .env and add your key.")
    sys.exit(1)

llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0.7)

# ----------------------------------------------------------------------
# Tools
# ----------------------------------------------------------------------

POSITION_PROMPT = PromptTemplate(
    input_variables=["situation"],
    template="""You are a negotiation expert.
Given the following negotiation, analyse both sides.

Negotiation: {situation}

Write a short position map with:
- What each side wants
- The user's leverage
- The user's target and walk-away point
- The realistic range where both sides can agree

Return ONLY the position map, nothing else.""",
)

PLAYBOOK_PROMPT = PromptTemplate(
    input_variables=["position_map"],
    template="""You are a calm negotiation coach.
Using this position map, write a playbook the user can follow.

Position map:
{position_map}

Write the playbook with:
- An opening statement
- 3 key talking points
- Responses to the 3 most likely pushbacks
- Trade-offs the user can offer

Write exact phrases the user can say. Keep them polite but confident.

Return ONLY the playbook, nothing else.""",
)


@tool
def analyze_negotiation_position(situation: str) -> str:
    """Analyse both sides of a negotiation and make a position map. Use this FIRST."""
    logger.info("[analyze_negotiation_position] analysing: %s", situation)
    return llm.invoke(POSITION_PROMPT.format(situation=situation)).content


@tool
def write_negotiation_playbook(position_map: str) -> str:
    """Write a playbook of exact phrases from the position map. Use AFTER analyze_negotiation_position."""
    logger.info("[write_negotiation_playbook] writing playbook")
    return llm.invoke(PLAYBOOK_PROMPT.format(position_map=position_map)).content


# ----------------------------------------------------------------------
# Chain: analyze first, then write the playbook
# ----------------------------------------------------------------------

def run_negotiation_prep(situation: str) -> str:
    """Run both steps in order and return the playbook."""
    position_map = analyze_negotiation_position.invoke({"situation": situation})
    playbook = write_negotiation_playbook.invoke({"position_map": position_map})
    return playbook


# ----------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------

def main() -> None:
    print("\nNEGOTIATION PREP AGENT (LangChain + OpenAI)")
    print("Describe your upcoming negotiation. Type 'quit' to exit.\n")

    while True:
        situation = input("Your negotiation: ").strip()
        if not situation:
            continue
        if situation.lower() in ("quit", "exit", "q"):
            break

        try:
            playbook = run_negotiation_prep(situation)
            print("\n" + "=" * 60)
            print(playbook)
            print("=" * 60 + "\n")
        except Exception as e:
            logger.error("Agent failed: %s", e)


if __name__ == "__main__":
    main()
