
from hindsight_memory import recall_incidents, store_incident, close_client
from groq_brain import analyze_incident


def handle_incident(incident):

    print("\nSearching past incidents...")

    past_incidents = recall_incidents(incident)

    if not past_incidents:
        past_incidents = ["No similar incidents found."]

    print("\nAnalyzing with AI...")

    analysis = analyze_incident(
        incident,
        "\n".join(past_incidents)
    )

    return analysis, past_incidents


def learn_from_resolution(incident, root_cause, solution, outcome):

    knowledge = f"""
Incident: {incident}

Confirmed Root Cause: {root_cause}

Resolution: {solution}

Outcome: {outcome}

This information was confirmed by an engineer.
"""

    return store_incident(knowledge)


def learn_from_feedback(incident, suggested_solution, feedback, correction):

    knowledge = f"""
Incident: {incident}

Previously Suggested Solution: {suggested_solution}

Engineer Feedback: {feedback}

Correction or Explanation: {correction}

Learning:
Use this feedback when analyzing similar future incidents.
Do not assume a failed solution will work again.
"""

    return store_incident(knowledge)


if __name__ == "__main__":

    new_incident = """
    Application server crashed.
    Users cannot access the website.
    """

    try:
        analysis, memories = handle_incident(new_incident)

        print("\n===== INCIDENT ANALYSIS =====")
        print(analysis)

        print("\n===== RETRIEVED MEMORIES =====")
        for memory in memories:
            print(memory)

    finally:
        close_client()
