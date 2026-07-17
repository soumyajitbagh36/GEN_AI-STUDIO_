import streamlit as st
import ollama


# Page Configuration
st.set_page_config(
    page_title="AI Email Generator",
    page_icon="✉️",
    layout="wide"
)


st.title("✉️ AI Email Generator")
st.write(
    "Generate professional emails using Ollama (No API Key Required)"
)


# User Inputs

recipient = st.text_input(
    "Recipient",
    placeholder="Example: Manager, Client, Professor"
)


purpose = st.text_area(
    "What is the email about?",
    placeholder="Example: Request leave for three days due to a family event"
)


tone = st.selectbox(
    "Email Tone",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Apology",
        "Follow-up",
        "Sales"
    ]
)


length = st.selectbox(
    "Email Length",
    [
        "Short",
        "Medium",
        "Detailed"
    ]
)


if st.button("Generate Email"):

    if purpose.strip() == "":
        st.warning(
            "Please describe the email purpose."
        )

    else:

        prompt = f"""
You are an expert email writer.

Write a {tone.lower()} email.

Recipient:
{recipient}

Purpose:
{purpose}

Length:
{length}

Requirements:
- Include a suitable subject line.
- Use proper greeting and closing.
- Make it clear and professional.
- Output only the email.
"""


        with st.spinner(
            "Generating email..."
        ):

            response = ollama.chat(
                model="llama3.2",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )


        email = response["message"]["content"]


        st.success(
            "Email Generated!"
        )


        st.subheader(
            "Generated Email"
        )

        st.text_area(
            "Email",
            email,
            height=400
        )


        st.download_button(
            label="Download Email",
            data=email,
            file_name="generated_email.txt",
            mime="text/plain"
        )