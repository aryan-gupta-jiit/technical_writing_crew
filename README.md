# Technical Writing Crew 📝

An AI-powered technical article generation system built with [CrewAI](https://crewai.com) that leverages multiple specialized AI agents to collaboratively research, plan, write, and edit comprehensive technical articles.

## 🌟 Overview

The Technical Writing Crew automates the entire technical article creation process through a multi-agent workflow. Each AI agent specializes in a specific aspect of technical writing:

- **Technical Researcher** - Gathers comprehensive information from online sources
- **Article Strategist** - Creates logical, well-structured article outlines
- **Technical Writer** - Writes clear, engaging prose with code examples
- **Technical Editor** - Reviews and refines content for technical accuracy and clarity

## ✨ Features

- 🤖 **Multi-Agent Collaboration** - Four specialized AI agents working in sequence
- 🔍 **Automated Research** - Web search integration via SerperDev for up-to-date information
- 📊 **Structured Workflow** - Sequential process from research to final formatted output
- 💻 **Local LLM Support** - Configured to use Ollama (llama3.2:3b) for privacy and cost-effectiveness
- 📄 **Markdown Output** - Generates publication-ready technical articles with proper formatting
- 🎯 **Code Examples** - Automatically includes relevant, well-formatted code snippets

## 🛠️ Technology Stack

- **Framework**: [CrewAI](https://crewai.com) 1.8.0
- **LLM**: Ollama (llama3.2:3b) running locally
- **Tools**: SerperDevTool for web search
- **Language**: Python 3.10+
- **Package Manager**: UV

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.10 or higher (but below 3.14)
- [UV](https://docs.astral.sh/uv/) package manager
- [Ollama](https://ollama.ai/) with llama3.2:3b model
- SerperDev API key (for web search functionality)

## 🚀 Installation

### 1. Install UV Package Manager

```bash
pip install uv
```

### 2. Clone and Setup the Project

Navigate to the project directory and install dependencies:

```bash
cd technical_writing_crew
crewai install
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory and add your API keys:

```env
SERPER_API_KEY=your_serperdev_api_key_here
CREWAI_TRACING_ENABLED=false
CREWAI_TELEMETRY_ENABLED=false
```

### 4. Setup Ollama

Ensure Ollama is running with the required model:

```bash
# Pull the model if you haven't already
ollama pull llama3.2:3b

# Start Ollama server (it should be running on http://localhost:11434)
ollama serve
```

## 📖 Usage

### Basic Usage

Run the crew with the default topic:

```bash
crewai run
```

This will generate a technical article on "Introduction to GraphQL" and save it as `technical_article.md` in the project root.

### Custom Topic

To write about a different topic, modify the `inputs` in `src/technical_writing_crew/main.py`:

```python
inputs = {
    'topic': 'Your Custom Technical Topic'
}
```

### Available Commands

```bash
# Run the crew
crewai run

# Train the crew
crewai train <n_iterations> <filename>

# Replay a specific task
crewai replay <task_id>

# Test the crew
crewai test <n_iterations> <model_name>
```

## 🏗️ Project Structure

```
technical_writing_crew/
├── src/
│   └── technical_writing_crew/
│       ├── config/
│       │   ├── agents.yaml          # Agent configurations
│       │   └── tasks.yaml           # Task definitions
│       ├── tools/                   # Custom tools (if any)
│       ├── crew.py                  # Main crew configuration
│       └── main.py                  # Entry point
├── knowledge/                       # Knowledge base files
│   └── user_preference.txt
├── .env                            # Environment variables
├── pyproject.toml                  # Project dependencies
├── technical_article.md            # Generated output
└── README.md                       # This file
```

## 🔧 Customization

### Modify Agent Behavior

Edit `src/technical_writing_crew/config/agents.yaml` to customize:
- Agent roles and goals
- Agent backstories and expertise
- Execution parameters

### Adjust Tasks

Edit `src/technical_writing_crew/config/tasks.yaml` to change:
- Task descriptions and requirements
- Expected outputs
- Task dependencies and context

### Change LLM Provider

Modify the `fast_llm` configuration in `src/technical_writing_crew/crew.py`:

```python
fast_llm = LLM(
    model="ollama/llama3.2:3b",
    temperature=0.3,
    base_url="http://localhost:11434",
    request_timeout=2400,
)
```

### Add Custom Tools

Create custom tools in the `src/technical_writing_crew/tools/` directory and integrate them with your agents.

## 📊 Workflow

The article generation follows this sequential process:

1. **Research Task** → Technical Researcher gathers information using web search
2. **Outline Task** → Article Strategist creates a structured outline
3. **Writing Task** → Technical Writer drafts the article with code examples
4. **Editing Task** → Technical Editor reviews and refines the content
5. **Formatting Task** → Final formatting and output to Markdown file

## 📝 Example Output

The crew generates comprehensive technical articles with:

- Clear introductions and conclusions
- Logical section organization
- Code examples with syntax highlighting
- Best practices and common pitfalls
- Additional resources and references

See `technical_article.md` for a sample output on "GraphQL Schema: Understanding the Building Blocks".

## 🐛 Troubleshooting

### Common Issues

**Ollama Connection Error**
```bash
# Ensure Ollama is running
ollama serve

# Verify the model is available
ollama list
```

**SerperDev API Errors**
- Check that your `SERPER_API_KEY` is correctly set in `.env`
- Verify your API key is valid at [SerperDev](https://serper.dev)

**Timeout Issues**
- Increase `request_timeout` in `crew.py` for slower systems
- Reduce `max_iterations` if agents are taking too long

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📚 Resources

- [CrewAI Documentation](https://docs.crewai.com)
- [CrewAI GitHub Repository](https://github.com/joaomdmoura/crewai)
- [Ollama Documentation](https://ollama.ai)
- [SerperDev API](https://serper.dev)

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [CrewAI](https://crewai.com) - Multi-agent AI framework
- Powered by [Ollama](https://ollama.ai) - Local LLM runtime
- Web search by [SerperDev](https://serper.dev)

---

**Need Help?**
- [CrewAI Discord Community](https://discord.com/invite/X4JWnZnxPb)
- [CrewAI Documentation Chat](https://chatg.pt/DWjSBZn)
- [GitHub Issues](https://github.com/joaomdmoura/crewai/issues)

---

*Created with ❤️ using CrewAI - Empowering AI agents to collaborate on complex tasks*
