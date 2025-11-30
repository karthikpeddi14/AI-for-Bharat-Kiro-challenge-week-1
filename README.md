# AI Model Recommender 🤖

An intelligent web application that helps you find the perfect AI/ML model for your specific use case. Get instant recommendations for both paid and open-source models with detailed performance metrics, quality assessments, and use case explanations.

## Features

✨ **Smart Use Case Matching** - AI-powered analysis matches your query to the most relevant use case
🎯 **Curated Model Database** - Comprehensive information on paid and open-source models
📊 **Detailed Metrics** - Latency, quality ratings, and performance characteristics
💬 **Conversational Recommendations** - Friendly AI-generated explanations
🆓 **100% Free** - No paid services required (uses free Gemini API tier)
🎨 **Beautiful UI** - Clean, modern Streamlit interface

## Supported Use Cases

- Text generation / natural-language content creation
- Question answering / summarization / document understanding
- Code generation / programming assistance
- Semantic search / information retrieval / RAG
- Text classification / sentiment analysis / document processing
- Machine translation / multilingual tasks
- Multimodal / vision-language tasks (image + text)
- Workflow automation / report generation / documentation drafting

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Gemini API Key
Get your free API key from: https://aistudio.google.com/app/apikey

### 3. Configure Environment
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```

Or set it as an environment variable in your system.

### 4. Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Enter your query in the search box (e.g., "I need a model for code generation")
2. Press Enter or click "🔍 Find Models"
3. View AI-generated recommendations comparing paid vs free options
4. Expand detailed sections to see performance metrics and specifications

### Example Queries

- "I want a model for images"
- "text generation for content writing"
- "chatbot for customer support"
- "code completion tool"
- "document summarization"
- "multilingual translation"

## Project Structure

```
.
├── app.py              # Main Streamlit application (contains all logic)
├── requirements.txt    # Python dependencies
├── .env               # Environment variables (create this)
├── README.md          # This file
└── archive/           # Archived development files
```

## How It Works

1. **Query Analysis** - Gemini AI analyzes your natural language query
2. **Use Case Matching** - Matches your query to predefined use cases in the database
3. **Model Retrieval** - Fetches detailed information about paid and open-source models
4. **AI Narration** - Generates friendly, conversational recommendations
5. **Display** - Shows results with expandable sections for detailed metrics

## Model Information Includes

- **Model Name** - Specific model or model family
- **Notes** - Common use cases and applications
- **Latency** - Response time and performance metrics
- **Quality** - Assessment of output quality and reliability
- **Trade-offs** - Comparison between paid and free options

## Technologies Used

- **Streamlit** - Web application framework
- **Google Gemini AI** - Natural language understanding and generation
- **Python 3.9+** - Core programming language
- **python-dotenv** - Environment variable management

## Notes

- Uses Gemini 2.0 Flash model (free tier available with generous limits)
- No web scraping or external searches - uses curated database
- All recommendations based on structured, verified data
- Completely free to use with no hidden costs

## Troubleshooting

**App won't start:**
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check that your `.env` file exists with a valid `GEMINI_API_KEY`

**No recommendations showing:**
- Verify your internet connection
- Check that your Gemini API key is valid
- Try rephrasing your query to be more specific

**Title not visible:**
- The title should appear in purple/blue color
- Try refreshing the page or clearing browser cache

## License

This project is open source and available for personal and commercial use.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
