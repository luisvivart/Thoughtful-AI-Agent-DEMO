# Thoughtful AI Agent

A chatbot application that combines rule-based question matching with AI-powered responses using Google's Gemini API. Built with Gradio for an intuitive web interface.

## Features

- **Intelligent Question Matching**: Uses fuzzy string matching to find the best answers from a predefined question database
- **AI Fallback**: Leverages Google Gemini 1.5 Flash for handling queries not covered in the knowledge base
- **Conversation History**: Maintains chat context for more natural interactions
- **Clean Web Interface**: Built with Gradio for easy deployment and use
- **Hybrid Approach**: Combines the reliability of rule-based responses with the flexibility of LLMs

## Architecture

The chatbot operates on a two-tier system:

1. **Primary Layer**: Fuzzy matching against predefined questions using `fuzzywuzzy`
2. **Fallback Layer**: Google Gemini API for unmatched queries

## Prerequisites
- Python 3.7+
- Google API key for Gemini access

## Installation
1. Clone the repository:
```bash
git clone https://github.com/luisvivart/Thoughtful-AI-Agent-DEMO.git
cd thoughtful-ai-agent-demo
```

2. Install required dependencies:
```bash
pip install gradio fuzzywuzzy google-generativeai python-dotenv
```

3. Set up your environment variables:
```bash
# Create a .env file in the project root
echo "GOOGLE_API_KEY=your_google_api_key_here" > .env
```

## Project Structure

```
├── app.py                 # Main application file
├── data_questions.py       # Question database
├── .env                   # Environment variables (not in repo)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Your Google API key for Gemini access

### Matching Threshold

The fuzzy matching threshold is set to 80% by default. You can adjust this in the `find_best_match()` function:

```python
def find_best_match(user_msg: str, threshold: int = 80):
```

### Gemini Configuration

The application uses these Gemini settings:
- Model: `gemini-1.5-flash`
- Temperature: 0.3 (for consistent responses)
- Max tokens: 300

## Usage

1. Start the application:
```bash
python main.py
```

2. Open your browser and navigate to:
```
http://localhost:7860
```

3. Start chatting with the AI agent!

## How It Works

### Question Matching Process

1. User submits a message
2. The system compares it against predefined questions using fuzzy string matching
3. If a match score ≥ 80% is found, the corresponding predefined answer is returned
4. If no good match is found, the query is sent to Google Gemini

### Conversation Context

The system maintains conversation history and provides the last 3 exchanges to Gemini for context-aware responses.

## Customization

### Adding New Questions

Edit `data_questions.py` to add new question-answer pairs:

```python
QUESTIONS = [
    {
        "question": "Your question here",
        "answer": "Your answer here"
    },
    # Add or edit entries...
]
```

### Styling

Modify the CSS in the `gr.Blocks()` section to customize the interface appearance.

### Server Configuration

The app runs on:
- Host: `0.0.0.0` (accessible from any IP)
- Port: `7860`
- Debug mode: Enabled

## Error Handling

- Fallback when Gemini API is unavailable
- Error logging for API issues
- User-friendly error messages

## Dependencies

- `gradio`: Web interface framework
- `fuzzywuzzy`: Fuzzy string matching
- `google-generativeai`: Google Gemini API client
- `python-dotenv`: Environment variable management

## Deployment

### Local Development
```bash
python main.py
```

### Production Deployment

For production deployment, consider:
- Setting `debug=False`
- Using a proper WSGI server
- Implementing proper logging
- Adding authentication if needed

## API Costs

This application uses Google Gemini 1.5 Flash, which has usage-based pricing. Monitor your API usage through the Google Cloud Console.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

[Add your license information here]

## Support

For issues related to:
- **Application bugs**: Create an issue in this repository
- **Gemini API**: Check [Google AI documentation](https://ai.google.dev/)
- **Gradio**: Visit [Gradio documentation](https://gradio.app/)

## Changelog

### v1.0.0
- Initial release with hybrid question matching and AI fallback
- Gradio web interface
- Conversation history support