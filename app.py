
import logging

import streamlit as st

from modules.retrieval import search_knowledge_base, is_ambiguous
from modules.ai_response import generate_ai_response


# Logger for debugging
logger = logging.getLogger(__name__)


# Page configuration
st.set_page_config(
    page_title="AI Troubleshooting Assistant",
    page_icon="🔧",
    layout="centered"
)


# Application heading
st.title("🔧 AI Troubleshooting Assistant")
st.caption("AI-powered technical support for L1/L2 engineers")

st.write(
    "Describe your technical issue below. "
    "The assistant will search its knowledge base "
    "and suggest troubleshooting steps."
)


# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Accept user input
user_query = st.chat_input("Describe your technical issue...")


if user_query:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    # Retrieve knowledge and generate response
    with st.spinner("Analyzing your issue..."):

        try:
            retrieved_issues = search_knowledge_base(user_query)

            # Check whether the retrieval results are ambiguous
            if is_ambiguous(retrieved_issues):

                ai_response = (
                    "I found multiple potentially relevant issues, "
                    "so I don't want to guess the cause.\n\n"
                    "Could you provide the exact error message or "
                    "transaction status and explain what happened?"
                )

                response_sources = []

            else:
                ai_response = generate_ai_response(
                    user_query,
                    retrieved_issues
                )

                response_sources = retrieved_issues

            st.session_state.messages.append({
                "role": "assistant",
                "content": ai_response,
                "sources": response_sources
            })

        except Exception:
            # Log technical details in the terminal
            logger.exception("Error while processing troubleshooting request")

            # Show a safe message to the user
            st.session_state.messages.append({
                "role": "assistant",
                "content": (
                    "Sorry, something went wrong while processing "
                    "your request. Please try again later. "
                    "If the problem continues, contact the support team."
                ),
                "sources": []
            })


# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display knowledge-base references
        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:
                with st.expander("View Knowledge Base Sources"):

                    for issue in sources:
                        st.write(
                            f"**{issue['id']} - {issue['title']}**"
                        )

                        st.caption(
                            f"Similarity score: "
                            f"{issue.get('similarity_score', 'N/A')}"
                        )
