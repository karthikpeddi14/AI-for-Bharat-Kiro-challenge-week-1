---
inclusion: always
---

# Coding Standards for AI Model Recommender

## Python Style
- Follow PEP 8 guidelines
- Use 4 spaces for indentation
- Maximum line length: 100 characters
- Use descriptive variable names

## Streamlit Best Practices
- Use `st.spinner()` for long-running operations
- Implement proper error handling with `st.error()` and `st.info()`
- Use session state for persistent data
- Keep UI responsive and user-friendly

## Error Handling
- Always catch exceptions gracefully
- Provide helpful error messages to users
- Include recovery suggestions in error messages
- Use try-except blocks for API calls

## Security
- Never hardcode API keys
- Use environment variables for sensitive data
- Validate user inputs
- Sanitize data before processing

## Performance
- Minimize API calls to Gemini
- Use caching where appropriate
- Keep JSON database in memory
- Optimize UI rendering

## Documentation
- Add docstrings to functions
- Comment complex logic
- Keep README.md updated
- Document API changes
