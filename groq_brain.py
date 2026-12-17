
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from the .env file.")

client = Groq(api_key=api_key)


def analyze_incident(incident, past_incidents):

    prompt = f"""
You are an experienced IT incident response engineer.

Analyze the current IT incident using the incident description
and historical information retrieved from Hindsight.

==================================================
NEW INCIDENT
==================================================

{incident}

==================================================
HINDSIGHT RETRIEVED MEMORIES
==================================================

{past_incidents}

==================================================
STRICT HISTORICAL MEMORY RULES
==================================================

1. Use ONLY the facts explicitly present in the
   Hindsight retrieved memories.

2. Never invent historical incidents, resolutions,
   engineer actions, or outcomes.

3. A recorded root cause does NOT prove that a
   particular solution was previously implemented.

4. Never claim that engineers terminated queries,
   changed database settings, added indexes, or
   implemented monitoring unless the retrieved
   memories explicitly confirm those actions.

5. Clearly separate:
   - Current incident observations
   - Verified historical facts
   - Possible explanations
   - Recommended actions

6. Never present a recommendation as a completed
   historical action.

7. If memories contain only a root cause but no
   verified resolution, write:
   "Historical memory confirms the root cause,
   but does not contain a verified resolution."

8. If no historical memories are available, write:
   "No historical memories were retrieved."

==================================================
ANALYSIS TASK
==================================================

Classify severity using these definitions:

Critical - Complete service outage or major business impact.
High - Major functionality affected.
Medium - Partial functionality affected.
Low - Minor issue with limited impact.

Provide the following sections:

1. INCIDENT SEVERITY

- Select Critical, High, Medium, or Low.
- Explain the reason for your selection.
- Consider the impact on users and business operations.

2. POSSIBLE ROOT CAUSES

- Identify likely technical causes.
- Explain why each cause matches the symptoms.
- Provide confidence levels.
- Separate observed facts from assumptions.

3. RECOMMENDED SOLUTION

- Give clear, ordered troubleshooting steps.
- Start with safe, read-only diagnostic checks.
- Explain which actions require engineer approval.
- Warn before suggesting actions that can affect production.
- Never execute production changes automatically.

4. PREVENTION STEPS

- Recommend monitoring and alerting.
- Suggest query performance improvements.
- Suggest appropriate connection-pool management.
- Recommend timeout and capacity reviews where relevant.

5. HISTORICAL KNOWLEDGE FROM HINDSIGHT

- Summarize only the retrieved memories.
- Explain which memories are relevant.
- State exactly what the memories confirm.
- Do not invent previous resolutions.
- If no confirmed resolution exists, explicitly say so.

6. FINAL SUMMARY

- Incident severity.
- Most likely root cause.
- Safest immediate next step.
- Whether a verified historical resolution is available.

==================================================
IMPORTANT SAFETY RULES
==================================================

- Do not assume the database is PostgreSQL unless confirmed.
- Do not recommend increasing database connection limits
  without capacity review.
- Do not recommend terminating database sessions
  without verifying their impact and obtaining approval.
- Treat all production changes as actions requiring
  authorized engineer review.
- Never claim that an incident is resolved without evidence.

Be accurate, professional, structured, and concise.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.1
    )

    return response.choices[0].message.content
