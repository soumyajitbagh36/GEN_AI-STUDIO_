import streamlit as st
import ollama

# 1. Page Configuration
st.set_page_config(page_title="Local AI Code Assistant", page_icon="💻", layout="wide")
st.title("💻 Private AI Code Assistant")
st.caption("Powered locally by Ollama (qwen2.5-coder)")

# 2. Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are an expert AI software engineer. Provide clean, well-commented, and efficient code snippets. Always specify language syntax blocks."}
    ]

# 3. Sidebar Configuration Options
st.sidebar.title("Configuration")
programming_lang = st.sidebar.selectbox("Preferred Language Focus", ["Python", "JavaScript", "C++", "HTML/CSS", "SQL", "No Preference"])
clear_chat = st.sidebar.button("Clear Chat History")

if clear_chat:
    st.session_state.messages = [st.session_state.messages[0]] # Keep system prompt

# 4. Display Existing Chat History
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 5. Handle User Input
if user_prompt := st.chat_input("Ask a coding question, request a script, or paste code to debug..."):
    
    # Context enhancement based on sidebar selection
    final_prompt = user_prompt
    if programming_lang != "No Preference" and "in " not in user_prompt.lower():
        final_prompt += f" (Focus target: {programming_lang})"

    # Display user message in chat
    st.chat_message("user").markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": final_prompt})

    # Generate response from Local Ollama Instance
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            # Call Ollama using a streaming response for the typing effect
            stream = ollama.chat(
                model='qwen2.5-coder:1.5b', # Match this with the model you pulled
                messages=st.session_state.messages,
                stream=True,
            )
            
            for chunk in stream:
                full_response += chunk['message']['content']
                response_placeholder.markdown(full_response + "▌")
                
            response_placeholder.markdown(full_response)
            
            # Save Assistant response to history
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Error connecting to Ollama: {e}. Ensure the Ollama app is running on your machine.")