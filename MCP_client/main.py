from dotenv import load_dotenv
import os
from langchain_cerebras import ChatCerebras
from mcp import StdioServerParameters as Params
import mcp.client.stdio as stdio
from mcp import ClientSession
import asyncio

load_dotenv()

async def run():
    # step 1 - file in paths
    server_script = os.path.abspath("MCP_server/main.py")
    python_executable = os.path.abspath("venv/Scripts/python.exe") # Updated for Windows pathing

    # step 2 - initialize llm 
    llm = ChatCerebras(model="llama3.1-8b") # Ensure model name is correct for Cerebras

    # step 3 - launching the parameters (FIXED TYPOS HERE)
    server_params = Params(command=python_executable, args=[server_script], env=os.environ.copy())

    # step 4 - connecting to the server
    async with stdio.stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            while True: # FIXED: Capital 'T'
                user_input = input("Ask PDF (or exit): ")
                if user_input.lower() in ["exit", "quit"]:
                    break   
                
                try:
                    mcp_response = await session.call_tool("ask_pdf", {"q": user_input})
                    context_text = mcp_response.content[0].text
                    
                    # FIXED: System prompt formatting and method calls
                    messages = [
                        ("system", f"You are an assistant to Nithiya, a AI-DS student. Use this pdf text: {context_text}. If you have the answer, respond concisely, else say 'I don't know'"),
                        ("human", user_input)
                    ]

                    ai_response = await llm.ainvoke(messages)
                    print(f"AI: {ai_response.content}\n")
                except Exception as e:
                    print("An error occurred:", str(e))

if __name__ == "__main__":
    asyncio.run(run())