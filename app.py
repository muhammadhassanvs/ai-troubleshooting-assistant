
import streamlit as st

from modules.retrieval import search_knowledge_base
from modules.ai_response import generate_ai_response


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

            ai_response = generate_ai_response(
                user_query,
                retrieved_issues
            )

            st.session_state.messages.append({
                "role": "assistant",
                "content": ai_response,
                "sources": retrieved_issues
            })

        except Exception as error:
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"An error occurred: {error}",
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
