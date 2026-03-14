import streamlit as st

st.title("FAQBot Chat App")

# FAQ knowledge base
faq = {
    "what is your name": "I am FAQBot.",
    "what are your working hours": "Our working hours are 9 AM to 5 PM.",
    "where is the office": "The office is located in the main building.",
    "how to contact support": "You can contact support at support@gmail.com."
}

# Chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("Enter your message")

if st.button("Send") and user_input:

    question = user_input.lower()
    answer = "Sorry, I don't understand."

    for q in faq:
        if q in question:
            answer = faq[q]
            break

    st.session_state.chat.append(("User", user_input))
    st.session_state.chat.append(("Bot", answer))

# Display chat history
for sender, msg in st.session_state.chat:
    st.write(f"**{sender}:** {msg}")