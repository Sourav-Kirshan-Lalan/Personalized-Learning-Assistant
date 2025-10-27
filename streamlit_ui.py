import streamlit as st
import requests

# --- FastAPI Backend URL ---
API_URL = "http://127.0.0.1:8000"

# --- Streamlit Page Config ---
st.set_page_config(
    page_title="Personalized Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Personalized Learning Assistant RAG")

# --- Sidebar: File Upload ---
st.sidebar.header("📂 Upload Course Material")
uploaded_pdf = st.sidebar.file_uploader("Upload a PDF file", type=["pdf"])
uploaded_pptx = st.sidebar.file_uploader("Upload a PPTX file", type=["pptx"])

if st.sidebar.button("🚀 Process Files"):
    if not uploaded_pdf and not uploaded_pptx:
        st.sidebar.error("Please upload at least one file.")
    else:
        files = {}
        if uploaded_pdf:
            files["pdf"] = (uploaded_pdf.name, uploaded_pdf, "application/pdf")
        if uploaded_pptx:
            files["pptx"] = (
                uploaded_pptx.name,
                uploaded_pptx,
                "application/vnd.openxmlformats-officedocument.presentationml.presentation",
            )

        with st.spinner("Processing your materials..."):
            response = requests.post(f"{API_URL}/upload/", files=files)

        if response.status_code == 200:
            st.sidebar.success("✅ Files processed successfully!")
            st.session_state["ready"] = True
        else:
            st.sidebar.error(f"❌ {response.json().get('detail', 'Error processing files')}")

# --- Tabs ---
tab1, tab2 = st.tabs(["💬 Chat", "📝 Practice Problems"])

# --- 💬 CHAT TAB ---
with tab1:
    st.subheader("Chat with your uploaded materials")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# --- 📝 PRACTICE TAB ---
with tab2:
    st.subheader("Generate Practice Problems")
    query = st.text_input("Enter a topic or concept")
    if st.button("Generate"):
        if not st.session_state.get("ready"):
            st.warning("Please upload and process your files first.")
        elif not query.strip():
            st.warning("Please enter a topic or concept.")
        else:
            with st.spinner("Generating practice problems..."):
                response = requests.post(f"{API_URL}/practice/", params={"query": query})
            if response.status_code == 200:
                        problems = response.json()["practice_problems"]
                        st.session_state.practice_problems = problems
            else:
                        st.error(f"Error: {response.text}")

        
        # Display practice problems
        if st.session_state.practice_problems:
            st.divider()
            st.subheader("Practice Problems")
            st.markdown(st.session_state.practice_problems)
            
            # Download button
            st.download_button(
                label="📥 Download Problems",
                data=st.session_state.practice_problems,
                file_name="practice_problems.txt",
                mime="text/plain"
            )

# --- 📥 Chat Input (Always at Bottom) ---
if prompt := st.chat_input("Ask something about your uploaded materials..."):
    if not st.session_state.get("ready"):
        st.warning("Please upload and process your files first.")
    else:
        # Display user message immediately
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Call backend
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = requests.post(f"{API_URL}/chat/", params={"question": prompt})

            if response.status_code == 200:
                answer = response.json().get("answer", "No answer found.")
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            else:
                error = response.json().get("detail", "Error occurred.")
                st.error(error)
