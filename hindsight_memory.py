
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

client = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

BANK_ID = os.getenv("HINDSIGHT_BANK_ID")


def store_incident(incident):
    if not BANK_ID:
        raise ValueError("HINDSIGHT_BANK_ID is missing.")

    client.retain(bank_id=BANK_ID, content=incident)
    return "Incident stored successfully!"


def recall_incidents(query):
    if not BANK_ID:
        raise ValueError("HINDSIGHT_BANK_ID is missing.")

    queries = [
        query,
        "Find confirmed engineer resolutions and outcomes for "
        "database connection pool exhaustion and long-running queries."
    ]

    memories = []
    seen = set()

    print("\n========== HINDSIGHT MEMORY RESULTS ==========")

    for search_query in queries:
        result = client.recall(
            bank_id=BANK_ID,
            query=search_query,
            budget="high",
            max_tokens=4096
        )

        for memory in result.results:
            content = getattr(memory, "text", None)

            if content and content.strip():
                content = content.strip()

                if content not in seen:
                    seen.add(content)
                    memories.append(content)
                    print(f"\nMemory {len(memories)}: {content}")

    # Keep the most relevant results, including resolution records.
    resolution_memories = [
        m for m in memories
        if any(word in m.lower() for word in [
            "resolved", "resolution", "cancelled",
            "recovered", "fixed", "successful"
        ])
    ]

    other_memories = [
        m for m in memories if m not in resolution_memories
    ]

    final_memories = (resolution_memories + other_memories)[:10]

    print("\n========== END OF MEMORY RESULTS ==========")

    return final_memories or ["No historical memories found."]


def close_client():
    try:
        client.close()
    except Exception as e:
        print(f"Client cleanup warning: {e}")
