# 🔬 Deep Research Agent

An AI-powered research assistant that performs comprehensive web research, generates detailed reports, and delivers them via email. Built with Google's Gemini AI and OpenAI Agents framework.

## 🌟 Features

- **🔍 Intelligent Web Search**: Multi-source web search using Serper API
- **🤖 AI-Powered Analysis**: Advanced content synthesis using Google's Gemini model
- **📊 Professional Reports**: Well-structured markdown reports with comprehensive analysis
- **📧 Email Integration**: Automated HTML email delivery of research reports
- **🎨 Modern UI**: Clean Gradio interface with real-time progress updates
- **⚡ Async Processing**: Concurrent search execution for faster results
- **❓ Query Clarification**: AI agent asks clarifying questions for better context
- **🔧 Modular Architecture**: Easy to extend and customize

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+**
- **API Keys Required:**
  - Google Gemini API (for AI processing)
  - Serper API (for web search)
  - Groq API (for query clarification)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/prince210k/Deep-Research-Agent.git
cd Deep-Research-Agent
```

2. **Install dependencies**
```bash
pip install -r Requirements.txt
```

3. **Set up environment variables**

Copy the template and configure your API keys:
```bash
cp .env.template .env
```

Edit `.env` with your API keys:
```env
# Required API Keys
GEMINI_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=your_serper_api_key_here
GROQ_API_KEY=your_groq_api_key_here

# Optional API Keys
SENDGRID_API_KEY=your_sendgrid_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

4. **Run the application**
```bash
python deep_research.py
```

The application will launch in your browser at `http://localhost:7860`

## 🏗️ Project Structure

```
Deep-Research-Agent/
├── deep_research.py          # Main Gradio web interface
├── research_manager.py       # Core research orchestration
├── search_agent.py          # Web search and content summarization
├── planner_agent.py         # Search strategy planning
├── writer_agent.py          # Report generation and formatting
├── emailer_agent.py         # Email composition and delivery
├── clarifier_agent.py       # Query clarification and enhancement
├── launch.py                # Application launcher with validation
├── Requirements.txt         # Python dependencies
├── .env.template           # Environment configuration template
├── README.md               # Project documentation
└── .env                    # Environment variables (create from template)
```

## 🔧 Configuration

### API Keys Setup

#### 1. Google Gemini API (Required)
- Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
- Create a new API key
- Add to `.env` as `GEMINI_API_KEY`

#### 2. Serper API (Required)
- Visit [Serper.dev](https://serper.dev)
- Sign up for a free account
- Get your API key from the dashboard
- Add to `.env` as `SERPER_API_KEY`

#### 3. Groq API (Required)
- Visit [Groq Console](https://console.groq.com/keys)
- Create an account and get an API key
- Add to `.env` as `GROQ_API_KEY`

#### 4. SendGrid API (Optional)
- Visit [SendGrid](https://sendgrid.com)
- Create an account and get an API key
- Add to `.env` as `SENDGRID_API_KEY`

### Using the Launcher

The project includes a launcher script that validates your setup:

```bash
python launch.py
```

This will:
- ✅ Check Python version compatibility
- ✅ Verify environment file exists
- ✅ Validate required dependencies
- ✅ Confirm API keys are configured
- 🚀 Launch the application if everything is ready

## 📊 How It Works

1. **Query Input**: User submits a research query through the Gradio interface
2. **Clarification**: AI agent analyzes the query and asks clarifying questions if needed
3. **Search Planning**: AI agent creates a strategic plan for multiple targeted searches
4. **Concurrent Search**: Multiple web searches are performed in parallel using Serper API
5. **Content Synthesis**: Gemini AI synthesizes search results into coherent insights
6. **Report Generation**: Professional markdown report is generated with proper formatting
7. **Email Delivery**: Optional HTML email delivery of the final report

## 🎯 Usage Examples

### Effective Research Queries

**Technology & AI**
```
"Latest developments in AI safety research and alignment techniques"
"Quantum computing breakthroughs and commercial applications"
```

**Business & Markets**
```
"Electric vehicle market trends and major manufacturer strategies"
"Remote work productivity tools comparison and adoption rates"
```

**Science & Research**
```
"Recent clinical trials for Alzheimer's disease treatments"
"Climate change impact on agricultural productivity"
```

**Current Events**
```
"Renewable energy policy changes and government incentives"
"Cybersecurity threats in financial services and mitigation strategies"
```

### Sample Output

The system generates comprehensive reports including:
- **Executive Summary** - Key findings and main conclusions
- **Detailed Analysis** - Comprehensive exploration of findings
- **Key Insights** - Critical takeaways and implications
- **Professional Formatting** - Clean markdown with proper structure
- **Email Delivery** - Optional HTML-formatted email delivery

## 🔍 Technical Details

### AI Models Used

- **Google Gemini 2.0 Flash**: Primary model for search summarization and report writing
- **Groq GPT-OSS-120B**: Used for query clarification and question generation
- **OpenAI Agents Framework**: Orchestrates multi-agent interactions

### Search Strategy

- **Multi-query Approach**: Generates 3 strategic search queries per research topic
- **Concurrent Execution**: All searches run simultaneously for efficiency
- **Intelligent Summarization**: AI synthesizes multiple sources into coherent insights
- **Fallback Handling**: Graceful degradation if individual searches fail

### Report Structure

- **Structured Format**: Consistent sections and professional presentation
- **Markdown Output**: Clean, readable formatting suitable for various uses
- **Comprehensive Coverage**: Balances depth with readability
- **Actionable Insights**: Focus on practical implications and recommendations

## 🛠️ Development

### Running in Development Mode

```bash
# Install development dependencies (if available)
pip install -r Requirements.txt

# Run with debug output
python deep_research.py
```

### Adding New Features

The modular architecture makes it easy to extend:

- **New Search Sources**: Modify `search_agent.py` to add alternative search providers
- **Different AI Models**: Update model configurations in agent files
- **Custom Report Formats**: Extend `writer_agent.py` for different output formats
- **Additional Integrations**: Add new agent modules following existing patterns

### Code Structure

Each agent follows a consistent pattern:
- **Initialization**: Load environment variables and configure AI clients
- **Core Functionality**: Implement the agent's primary task
- **Error Handling**: Graceful failure handling and logging
- **Integration**: Work seamlessly with the research manager

## 🐛 Troubleshooting

### Common Issues

**API Key Errors**
- Ensure all required API keys are set in `.env`
- Check API key validity and account quotas
- Verify correct API key format

**Search Failures**
- Confirm Serper API key and usage limits
- Check internet connectivity
- Review search query complexity

**Report Generation Issues**
- Validate Gemini API key and permissions
- Check for API rate limits or temporary outages
- Ensure sufficient context in search results

**UI Not Loading**
- Verify port 7860 is available
- Check firewall settings
- Try running with different host/port settings

**Import Errors**
- Ensure all dependencies are installed: `pip install -r Requirements.txt`
- Check Python version compatibility (3.8+)
- Verify virtual environment activation

### Debug Mode

Enable detailed logging by modifying the agent files:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Validation

Use the launcher for comprehensive validation:
```bash
python launch.py
```

This will identify and report any configuration or dependency issues.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes following existing code patterns
4. Test thoroughly with the launcher script
5. Submit a pull request with a clear description

### Development Guidelines

- **Code Style**: Follow existing patterns and naming conventions
- **Error Handling**: Implement proper exception handling and logging
- **Documentation**: Add docstrings and comments for new functionality
- **Testing**: Validate changes using the launcher script
- **Dependencies**: Update `Requirements.txt` for new dependencies

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Google Gemini** - Advanced AI capabilities for content synthesis
- **Serper.dev** - Reliable web search API
- **Groq** - Fast AI inference for query processing
- **Gradio** - Excellent web interface framework
- **OpenAI Agents** - Agent orchestration framework
- **SendGrid** - Email delivery service

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the troubleshooting section above
- Review the configuration documentation
- Validate your setup using `python launch.py`

---

**Made with ❤️ by [Prince](https://github.com/prince210k)**

*Transform any question into comprehensive, professional research in minutes.*