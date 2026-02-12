import sys
import os

# Mocking ChatMemory and AIHandler for local test
from ai_server import memory, AIHandler

class MockHandler(AIHandler):
    def __init__(self):
        pass

handler = MockHandler()

test_queries = [
    "draft a cold email for Leslie Knope",
    "make an email for Ron Swanson",
    "write outreach for April Ludgate",
    "create email for Tom Haverford",
    "draft outreach for Ben Wyatt",
    "make cold email for Chris Traeger"
]

print("\n--- Uniqueness & Stability Verification ---")
responses = []
for i in range(3):
    query = "make a cold email for Tony Stark"
    print(f"Sampling response {i+1}...")
    resp = handler.generate_response(query)
    responses.append(resp)
    
    # Anti-JSON Check
    if "{" in resp or '"' + "output" in resp:
        print(f"[CRITICAL] JSON artifact detected in response {i+1}!")
    else:
        print(f"[OK] No JSON artifacts detected.")

# Uniqueness Check
if responses[0] == responses[1] or responses[1] == responses[2]:
    print("[WARNING] Non-unique responses detected! AI might be repeating templates.")
else:
    print("[OK] All sampled responses are unique.")

print("\nVerification Complete.")
