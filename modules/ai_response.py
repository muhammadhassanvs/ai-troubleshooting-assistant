
import os

from dotenv import load_dotenv
from google import genai


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_ai_response(user_query, retrieved_issues):
    """Generate a grounded troubleshooting response using retrieved KB entries."""

    if not retrieved_issues:
        return (
            "I couldn't find a sufficiently relevant solution in the "
            "knowledge base. Please provide more details about the issue."
        )

    knowledge_context = ""

    for issue in retrieved_issues:
        knowledge_context += f"""
Issue ID: {issue.get('id', 'N/A')}
Title: {issue.get('title', 'N/A')}
Category: {issue.get('category', 'N/A')}

Symptoms:
{issue.get('symptoms', [])}

Possible Causes:
{issue.get('possible_causes', [])}

Diagnostic Checks:
{issue.get('diagnostic_checks', [])}

Known Resolutions:
{issue.get('known_resolutions', [])}

Escalation Team:
{issue.get('escalation_team', 'N/A')}

---
"""

    prompt = f"""
You are an AI troubleshooting assistant for L1/L2 technical support.

Your task is to help support engineers investigate issues using
ONLY the supplied knowledge base information.

USER ISSUE:
{user_query}

RETRIEVED KNOWLEDGE BASE ENTRIES:
{knowledge_context}

STRICT RULES:

1. Use only facts and procedures explicitly present in the
   retrieved knowledge base entries.

2. Do not invent technical explanations, causes, diagnostic
   checks, commands, configurations, or resolutions.

3. Possible causes are hypotheses, NOT confirmed findings.
   Always describe them as possibilities.

4. Use diagnostic checks only as investigation steps.
   Do not claim that a check has already been performed.

5. Use known resolutions only as documented.
   Do not add extra actions or modify the documented procedures.

6. Do not combine information from different KB entries
   unless it is directly relevant to the user's issue.

7. Prioritize the most relevant KB entry.
   Do not present a less relevant entry as equally applicable.

8. If the available information is insufficient, explain
   what is missing and ask a specific clarification question.

9. Never claim that an issue has been fixed unless the user
   explicitly confirms it.

10. For payment-related issues, never recommend initiating
    another payment until the original transaction status
    has been confirmed.

11. Mention only escalation teams listed in the retrieved
    knowledge base entries.

12. Do not expose similarity scores as confidence percentages.

RESPONSE FORMAT:

### Possible Issue
Explain the most relevant potential issue without claiming
that its cause is confirmed.

### Troubleshooting Steps
Provide numbered steps using only documented diagnostic checks.

### Known Resolutions
List only resolutions explicitly documented in the KB.
If there are none relevant, say so.

### Escalation Team
Mention the documented escalation team.

### Knowledge Base Reference
Mention the relevant KB ID and title.

Keep the response concise and use simple English.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    if not response.text:
        return (
            "I couldn't generate a troubleshooting response. "
            "Please try again."
        )

    return response.text
