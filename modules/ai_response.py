
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_ai_response(user_query, retrieved_issues):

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
        Symptoms: {issue.get('symptoms', [])}
        Possible Causes: {issue.get('possible_causes', [])}
        Diagnostic Checks: {issue.get('diagnostic_checks', [])}
        Known Resolutions: {issue.get('known_resolutions', [])}
        Escalation Team: {issue.get('escalation_team', 'N/A')}
        """

    prompt = f"""
    You are an AI technical troubleshooting assistant for L1/L2 support.

    USER ISSUE:
    {user_query}

    KNOWLEDGE BASE INFORMATION:
    {knowledge_context}

    INSTRUCTIONS:
    1. Use only the information provided in the knowledge base.
    2. Do not invent causes, diagnostic checks, or resolutions.
    3. Explain the issue in simple English.
    4. Provide numbered troubleshooting steps.
    5. Mention the likely escalation team when available.
    6. Mention the relevant knowledge base Issue ID.
    7. If the knowledge base does not contain enough information,
       clearly say so and ask for more details.
    8. Never claim that an issue has been fixed unless the user confirms it.

    Format your response with these sections:
    - Possible Issue
    - Troubleshooting Steps
    - Known Resolutions
    - Escalation Team
    - Knowledge Base Reference
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
