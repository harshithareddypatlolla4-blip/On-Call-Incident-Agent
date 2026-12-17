
from groq_brain import analyze_incident

incident = """
Application server crashed.
Users cannot access the website.
"""

past_incidents = """
A previous application server crashed because
the database connection limit was exceeded.
Increasing the database connection pool fixed it.
"""

print("Analyzing incident...")

result = analyze_incident(incident, past_incidents)

print("\nAI Analysis:")
print(result)
