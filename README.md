# Model Context Protocol (MCP) - AI Study Assistant

A sophisticated AI-powered study assistant built on the **Model Context Protocol** framework. This project demonstrates MCP integration with LLMs to create intelligent document-based chatbots using PDF files as knowledge sources.

## Overview

This project implements a multi-component system for querying and analyzing PDF documents using advanced AI models. It consists of:
- **MCP Server**: FastMCP-based backend that handles PDF extraction and processing
- **MCP Client**: Async client for communicating with the server
- **Streamlit GUI**: Beautiful, interactive chat interface for users
- **LLM Integration**: Powered by Cerebras AI (llama3.1-8b model)

## Project Structure

```
MCP/
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── chatbot.py               # Simple terminal chatbot (standalone)
├── MCP_server/
│   └── main.py              # FastMCP server - PDF tool handler
├── MCP_client/
│   ├── main.py              # Async client for MCP server
│   └── gui.py               # Streamlit web interface
└── venv/                    # Python virtual environment
```

## Features

✨ **Key Capabilities:**
- 📄 PDF Content Extraction & Search - Intelligent text extraction with keyword-based filtering
- 🤖 AI-Powered Responses - LLM-augmented answers using context from PDFs
- 💬 Multiple Interfaces - Terminal CLI, Python async client, and Streamlit GUI
- 🔄 Model Context Protocol - Async stdio-based server-client architecture
- ⚡ Real-time Processing - Streaming responses with error handling

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/Model-context-protocol.git
   cd Model-context-protocol
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the project root with your API keys:
   ```env
   CEREBRAS_API_KEY=your_api_key_here
   ```

5. **Add your PDF:**
   Place your PDF file (e.g., `OS_unit1.pdf`) in the project root directory, or update the path in `MCP_server/main.py`:
   ```python
   f = os.path.join(os.path.dirname(__file__),"..","YOUR_PDF_NAME.pdf")
   ```

## Usage

### 1. Streamlit GUI (Recommended)
The most user-friendly interface with chat history and real-time responses:

```bash
# Navigate to MCP_client directory
cd MCP_client

# Run Streamlit app
streamlit run gui.py
```

Then open your browser to `http://localhost:8501`

### 2. Async Python Client
Direct Python integration with async/await support:

```bash
# From project root
python MCP_client/main.py
```

Then type your questions:
```
Ask PDF (or exit): What is a Process Control Block?
```

### 3. Simple Terminal Chatbot
Basic standalone chatbot without PDF context:

```bash
python chatbot.py
```

## Application Flow

```
User Input
    ↓
[Streamlit GUI / CLI Interface]
    ↓
[MCP Client] (Parallel Processing)
    ↓ ↓
[MCP Server]     [LLM - ChatCerebras]
    ↓ ↓
[PDF Extraction] [Context Processing]
    ↓ ↓
[Keyword Filter] [Prompt Engineering]
    ↓ ↓
[Extracted Context] → [Enhanced LLM Response]
    ↓
[Display to User]
```

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `mcp` | Latest | Model Context Protocol framework |
| `pypdf` | Latest | PDF text extraction |
| `langchain_cerebras` | Latest | LLM integration |
| `streamlit` | Latest | Web UI framework |
| `python-dotenv` | Latest | Environment variable management |

*See `requirements.txt` for complete list*

## Key Components

### MCP Server (`MCP_server/main.py`)
- Exposes `ask_pdf()` tool for PDF querying
- Handles intelligent text extraction and filtering
- Returns relevant context based on keywords
- Implements smart context truncation (max 5000 chars)

### MCP Client (`MCP_client/main.py`)
- Establishes stdio connection to server
- Manages async client session
- Integrates with Cerebras LLM
- Implements system prompts for personalized responses

### Streamlit GUI (`MCP_client/gui.py`)
- Light blue & white theme with responsive design
- Chat history management
- Real-time error handling
- Settings sidebar with conversation control

## Configuration

### LLM Model Selection
Update the model name in client files (current: `llama3.1-8b`):
```python
llm = ChatCerebras(model="llama3.1-8b")
```

### System Prompts
Customize AI behavior in `MCP_client/main.py` or `gui.py`:
```python
messages = [
    ("system", "You are an assistant to Nithiya..."),
    ("human", user_input)
]
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| API key errors | Verify `.env` file has correct `CEREBRAS_API_KEY` |
| PDF not found | Check file path in `MCP_server/main.py` |
| Server connection fails | Ensure server starts: `python MCP_server/main.py` |
| Streamlit won't load | Try `streamlit run --logger.level=debug gui.py` |

## Environment Variables

```env
CEREBRAS_API_KEY=your_cerebras_api_key
```

## Future Enhancements

- [ ] Support for multiple PDFs
- [ ] RAG (Retrieval-Augmented Generation) integration
- [ ] Vector embeddings for semantic search
- [ ] User authentication & session management
- [ ] Conversation persistence to database
- [ ] PDF upload feature in GUI
- [ ] Alternative LLM providers (OpenAI, Anthropic)

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Author

Created as a demonstration of Model Context Protocol capabilities for intelligent document analysis and AI-powered study assistance.

---

**Note**: This project requires valid API keys from Cerebras AI. Get your free API key at [cerebras.ai](https://cerebras.ai)
