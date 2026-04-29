import streamlit as st
from llm import generate_response
from feedback import save_feedback, load_data, clean_feedback

st.title("LLM Feedback Collection System")

# Session state to store response
if "response" not in st.session_state:
    st.session_state.response = ""
if "question" not in st.session_state:
    st.session_state.question = ""

# User input
question = st.text_input("Enter your question:")

# Generate response
if st.button("Generate Response"):
    if question:
        st.session_state.response = generate_response(question)
        st.session_state.question = question

# Show response if available
if st.session_state.response:
    st.subheader("LLM Response:")
    st.write(st.session_state.response)

    # Rating input
    rating = st.slider("Rate the response (1-5):", 1, 5)

    # Submit feedback button (OUTSIDE previous button)
    if st.button("Submit Feedback"):
        save_feedback(
            st.session_state.question,
            st.session_state.response,
            rating
        )
        st.success("Feedback saved!")

# Show stored feedback
st.subheader("Stored Feedback")

data = load_data()

if data:
    cleaned = clean_feedback(data)

    st.write("### Cleaned Feedback (Noise Removed)")
    for d in cleaned:
        st.write(d)
else:
    st.write("No feedback yet.")