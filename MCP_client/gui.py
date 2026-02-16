import streamlit as st
import asyncio
import os
from dotenv import load_dotenv
from langchain_cerebras import ChatCerebras
from mcp import StdioServerParameters as Params
import mcp.client.stdio as stdio
from mcp import ClientSession

# Load API keys
load_dotenv()

# --- 1. STYLING (Light Blue & White) ---
st.set_page_config(page_title="Nithiya's Study Assistant", page_icon="📖")

st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background-color: #E3F2FD; 
    }
    /* Chat message styling */
    .stChatMessage {
        background-color: #FFFFFF !important;
        border: 1px solid #BBDEFB;
        border-radius: 15px;
    }
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #BBDEFB;
    }
    /* Input box focus color */
    .stTextInput>div>div>input {
        border-color: #64B5F6;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. CORE LOGIC ---
async def fetch_ai_response(user_query):
    """Bridges the Streamlit UI to the MCP Server"""
    server_script = os.path.abspath("MCP_server/main.py")
    python_exe = os.path.abspath("venv/Scripts/python.exe") # Adjust path if needed
    
    server_params = Params(command=python_exe, args=[server_script], env=os.environ.copy())
    
    async with stdio.stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Get data from PDF tool
            mcp_response = await session.call_tool("ask_pdf", {"q": user_query})
            context = mcp_response.content[0].text
            
            # Call Cerebras LLM
            llm = ChatCerebras(model="llama3.1-8b")
            messages = [
                ("system", f"Assistant for Nithiya (AI-DS student). Context: {context}. Be concise. If unknown, say 'I don't know'."),
                ("human", user_query)
            ]
            
            response = await llm.ainvoke(messages)
            return response.content

# --- 3. UI INTERFACE ---
st.sidebar.title("Settings")
st.sidebar.info("Currently searching: **OS_unit1.pdf**")
if st.sidebar.button("Clear Conversation"):
    st.session_state.messages = []
    st.rerun()

st.title("🤖 AI-DS Study Bot")
st.write("Hello Nithiya! Ask me anything about your Operating Systems unit.")

# Initialize history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("What is a Process Control Block?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Reading PDF and thinking..."):
            try:
                # Running the async logic
                full_response = asyncio.run(fetch_ai_response(prompt))
                st.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Error connecting to MCP Server: {e}")