---
inclusion: always
---

# AI Model Recommender Project Context

## Project Overview
This is an AI Model Recommender web application built with Streamlit that helps users find the best AI/ML models for their specific use cases.

## Tech Stack
- **Framework**: Streamlit
- **AI Model**: Google Gemini 2.0 Flash
- **Language**: Python 3.9+
- **Key Libraries**: streamlit, google-generativeai, python-dotenv

## Project Structure
- `app.py` - Main application containing all logic and UI
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (GEMINI_API_KEY)
- `archive/` - Old development files (not used in production)

## Key Features
1. Natural language query processing
2. Smart use case matching from predefined database
3. AI-generated conversational recommendations
4. Detailed model comparisons (paid vs open-source)
5. Performance metrics display (latency, quality)

## Development Guidelines

### Code Style
- Keep code minimal and focused
- Use clear variable names
- Add comments for complex logic
- Follow Streamlit best practices

### When Making Changes
- Test the app after changes: `streamlit run app.py`
- Ensure error handling is graceful with user-friendly messages
- Maintain the clean, modern UI aesthetic
- Keep the JSON database structure intact

### Environment Setup
- Always use `.env` file for API keys
- Never commit `.env` to version control
- Gemini API key is required for the app to function

## Use Case Database
The app contains a curated JSON database with 8 main use cases:
1. Text generation / natural-language content creation
2. Question answering / summarization / document understanding
3. Code generation / programming assistance
4. Semantic search / information retrieval / RAG
5. Text classification / sentiment analysis / document processing
6. Machine translation / multilingual tasks
7. Multimodal / vision-language tasks (image + text)
8. Workflow automation / report generation / documentation drafting

Each use case includes:
- Paid model recommendations with specs
- Open-source model recommendations with specs
- Latency metrics
- Quality assessments
- Use case notes

## Common Tasks

### Running the App
```bash
streamlit run app.py
```

### Installing Dependencies
```bash
pip install -r requirements.txt
```

### Adding New Use Cases
Edit the `llm_use_cases` dictionary in `app.py` following the existing structure.

### Updating UI
Modify the CSS in the `st.markdown()` section at the top of `app.py`.

## Troubleshooting
- If title not visible: Check CSS color settings
- If no recommendations: Verify GEMINI_API_KEY in .env
- If search not working: Check Gemini API quota/connectivity
