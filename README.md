# 🔬 Deep Research Agent

An advanced AI-powered research assistant that performs comprehensive, multi-source research on any topic and generates detailed reports with professional formatting.

## 🌟 Features

- **🔍 Intelligent Web Search**: Multi-source web search with smart query analysis
- **🤖 AI-Powered Synthesis**: Advanced AI synthesis using Google's Gemini model  
- **📊 Comprehensive Reports**: Detailed markdown reports with proper formatting
- **📧 Email Integration**: Automated email delivery of research reports
- **🎨 Modern UI**: Beautiful Gradio interface with real-time progress tracking
- **⚡ Async Processing**: Fast concurrent search and processing
- **💾 Smart Caching**: Intelligent caching to avoid redundant API calls
- **🔧 Configurable**: Extensive configuration options and environment setup

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- API keys for:
  - Google Gemini API
  - Serper (Google Search) API
  - SendGrid (for email functionality)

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

Create a `.env` file in the project root:
```env
# Required API Keys
GEMINI_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=your_serper_api_key_here

# Optional API Keys
SENDGRID_API_KEY=your_sendgrid_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
GROQ_API_KEY=your_groq_api_key_here

# Optional Configuration
GRADIO_PORT=7860
GRADIO_HOST=0.0.0.0
GRADIO_SHARE=false
MAX_SEARCH_RESULTS=6
DEFAULT_SENDER_EMAIL=your_email@example.com
DEFAULT_RECIPIENT_EMAIL=recipient@example.com
```

4. **Run the application**
```bash
python deep_research.py
```

The application will launch in your browser at `http://localhost:7860`

## 🏗️ Project Structure

```
Deep-Research-Agent/
├── deep_research.py          # Main Gradio application
├── research_manager.py       # Core research orchestration
├── search_agent.py          # Web search and summarization
├── planner_agent.py         # Search strategy planning
├── writer_agent.py          # Report generation
├── emailer_agent.py         # Email functionality
├── config.py                # Configuration management
├── Requirements.txt         # Python dependencies
├── README.md               # Project documentation
├── .env                    # Environment variables (create this)
└── __pycache__/           # Python cache files
```

## 🔧 Configuration

### API Keys Setup

#### 1. Google Gemini API
- Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
- Create a new API key
- Add to `.env` as `GEMINI_API_KEY`

#### 2. Serper API (Google Search)
- Visit [Serper.dev](https://serper.dev)
- Sign up for a free account
- Get your API key from the dashboard
- Add to `.env` as `SERPER_API_KEY`

#### 3. SendGrid API (Optional - for email)
- Visit [SendGrid](https://sendgrid.com)
- Create an account and get an API key
- Add to `.env` as `SENDGRID_API_KEY`

### Customization Options

You can customize the application behavior by modifying these environment variables:

- `GRADIO_PORT`: Port for the web interface (default: 7860)
- `GRADIO_HOST`: Host for the web interface (default: 0.0.0.0)
- `GRADIO_SHARE`: Enable public sharing (default: false)
- `MAX_SEARCH_RESULTS`: Number of search results to process (default: 6)
- `CACHE_EXPIRY_HOURS`: Cache expiration time (default: 1)

## 📊 How It Works

1. **Query Analysis**: The system analyzes your research query to determine if web search is needed
2. **Search Planning**: AI agent creates a strategic plan for multiple targeted searches
3. **Concurrent Searching**: Multiple searches are performed in parallel for efficiency
4. **Content Synthesis**: AI synthesizes search results into coherent insights
5. **Report Generation**: Professional markdown report is generated with proper formatting
6. **Email Delivery**: Optional email delivery of the final report

## 🎯 Usage Examples

### Research Queries That Work Well:

- **Current Events**: "Latest developments in renewable energy technology 2024"
- **Market Analysis**: "Current trends in artificial intelligence investments"
- **Scientific Research**: "Recent breakthroughs in quantum computing"
- **Industry Reports**: "State of remote work in 2024"
- **Technology Trends**: "Emerging trends in blockchain technology"

### Sample Output:

The system generates comprehensive reports with:
- Executive summary
- Detailed analysis sections
- Key insights and findings
- Statistical data and trends
- Follow-up research suggestions
- Professional markdown formatting

## 🔍 Advanced Features

### Smart Query Analysis
The system automatically determines whether your query needs current web data or can be answered from existing knowledge.

### Intelligent Caching
Reduces API costs and improves performance by caching search results for similar queries.

### Progress Tracking
Real-time updates show the research progress through each stage of the process.

### Error Handling
Robust error handling ensures the system continues working even if individual components fail.

## 🛠️ Development

### Running in Development Mode

```bash
# Install development dependencies
pip install -r Requirements.txt

# Run with debug logging
python deep_research.py
```

### Adding New Features

The modular architecture makes it easy to extend:

- **New Search Sources**: Modify `search_agent.py`
- **Different AI Models**: Update model configurations in agent files
- **Custom Report Formats**: Extend `writer_agent.py`
- **Additional Integrations**: Add new agent modules

## 📝 API Documentation

### ResearchManager Class

Main orchestrator for the research process.

```python
manager = ResearchManager()
async for update in manager.run("your query"):
    print(update)  # Progress updates and final report
```

### Configuration Management

```python
from config import api_config, app_config, check_configuration

# Validate configuration
if check_configuration():
    # Start application
    pass
```

## 🐛 Troubleshooting

### Common Issues

1. **API Key Errors**
   - Ensure all required API keys are set in `.env`
   - Check API key validity and quotas

2. **Search Failures** 
   - Verify Serper API key and quota
   - Check internet connectivity

3. **Report Generation Issues**
   - Ensure Gemini API key is valid
   - Check for API rate limits

4. **UI Not Loading**
   - Check if port 7860 is available
   - Try a different port using `GRADIO_PORT` environment variable

### Debug Mode

Set logging level for detailed debugging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini for AI capabilities
- Serper.dev for search API
- Gradio for the web interface
- OpenAI Agents framework

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the troubleshooting section
- Review the configuration documentation

---

**Made with ❤️ by [Prince](https://github.com/prince210k)**