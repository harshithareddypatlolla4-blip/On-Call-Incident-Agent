
from hindsight_memory import store_incident, recall_incidents, close_client

# Sample incident
incident = """
Incident ID: INC-001
Problem: Application server crashed.
Root Cause: Database connection limit exceeded.
Solution: Increased the database connection pool.
Result: Application started working successfully.
"""

# Store incident in Hindsight
print("Storing incident...")
message = store_incident(incident)
print(message)

# Recall the stored incident
print("\nSearching previous incidents...")

memories = recall_incidents(
    "What caused the previous application server crash?"
)

for memory in memories:
    print(memory)
close_client()
