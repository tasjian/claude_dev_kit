
# Claude Dev Kit

This project provides a Claude-based development kit using FastAPI, ChromaDB, tool calling, and agent orchestration patterns.

## Features

- Claude-3 API wrapper
- Local MCP server for routing tasks
- Prompt testing and eval harness
- Semantic memory using ChromaDB
- Tool calling emulation
- LangChain integration
- CrewAI integration placeholder

## Setup

1. Install requirements:
```bash
pip install -r requirements.txt
```

2. Add your Claude API key to `.env`

3. Run the server:
```bash
uvicorn mcp_server.main:app --reload
```

4. Test prompts:
```bash
python prompts/test_prompts.py
```

5. Evaluate multiple prompts:
```bash
python tests/prompt_eval.py
```

Enjoy!
