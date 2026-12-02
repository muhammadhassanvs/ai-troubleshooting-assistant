
from modules.retrieval import search_knowledge_base
from modules.ai_response import generate_ai_response

# Example technical issue
user_query = "My payment API is returning a 500 internal server error"

# Step 1: Retrieve relevant knowledge-base entries
retrieved_issues = search_knowledge_base(user_query)

print("\n--- RETRIEVED KNOWLEDGE ---")
for issue in retrieved_issues:
    print(issue["id"], "-", issue["title"])

# Step 2: Generate a troubleshooting response using Gemini
print("\n--- AI TROUBLESHOOTING RESPONSE ---")

ai_response = generate_ai_response(user_query, retrieved_issues)

print(ai_response)
