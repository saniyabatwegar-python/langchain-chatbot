

##  how is the Project Structure


l1-01-langchain-chatbot/
├── src/
│   ├── __init__.py
│   ├── config.py      # Environment variable loading and settings validation
│   ├── prompts.py     # System instructions and ChatPromptTemplate builder
│   ├── memory.py      # Session memory store and history trimming helper
│   ├── chatbot.py     # Core LCEL chain, memory wrapper, and error handling
│   └── cli.py         # Interactive CLI loop and session commands (/new, /clear, /exit)
├── .env.example       # Template for environment variables
├── .env               # Local secrets and configuration (git-ignored)
├── requirements.txt   # Python dependencies
├── sample_interaction.txt
└── README.md