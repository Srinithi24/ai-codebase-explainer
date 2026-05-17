# AI Codebase Explainer

An AI-powered developer tool that ingests entire codebases and generates natural-language explanations of architecture, module dependencies, and function-level logic.

## Features

- **Multi-Language Support**: Analyze Python, JavaScript, and Java codebases
- **AI-Powered Analysis**: Uses OpenAI GPT-4 to understand code architecture and generate explanations
- **Architecture Overview**: Automatic generation of high-level system architecture diagrams
- **Dependency Graph**: Visualize module and function dependencies
- **Function Explanations**: Get detailed explanations of what functions do and how they interact
- **Fast Onboarding**: Help new engineers understand legacy codebases quickly

## Tech Stack

- **Backend**: Python (Flask)
- **Frontend**: React
- **AI**: OpenAI GPT-4 API
- **Languages**: Python, JavaScript, Java parsers

## Project Structure

```
ai-codebase-explainer/
├── backend/                 # Python Flask server
│   ├── parsers/            # Language-specific parsers
│   ├── models/             # Data models
│   ├── services/           # OpenAI integration
│   ├── routes/             # API endpoints
│   ├── main.py
│   └── requirements.txt
├── frontend/               # React web app
│   ├── src/
│   ├── package.json
│   └── ...
├── .env.example
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- OpenAI API key

### Backend Setup

1. Create and activate Python virtual environment:
```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file from template:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

4. Run Flask server:
```bash
python main.py
```

Server will run on `http://localhost:5000`

### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

2. Start development server:
```bash
npm start
```

App will run on `http://localhost:3000`

## API Endpoints

### `/api/upload` (POST)
Upload a codebase for analysis

**Request:**
```json
{
  "files": [/* file objects */]
}
```

**Response:**
```json
{
  "analysis_id": "uuid",
  "status": "processing"
}
```

### `/api/analyze/<analysis_id>` (GET)
Get analysis results

**Response:**
```json
{
  "architecture": "...",
  "dependencies": {...},
  "functions": [...]
}
```

## Usage

1. Open http://localhost:3000
2. Upload a codebase (single file or folder)
3. Wait for analysis to complete
4. Explore architecture, dependencies, and function explanations
5. Use generated documentation for onboarding

## Development

### Adding Support for New Languages

1. Create a new parser in `backend/parsers/`
2. Implement `BaseParser` interface
3. Register in `backend/parsers/__init__.py`
4. Update upload validation

### Customizing Prompts

Edit prompts in `backend/services/openai_service.py`:
- `ARCHITECTURE_PROMPT`
- `DEPENDENCIES_PROMPT`
- `FUNCTION_EXPLANATION_PROMPT`

## Performance & Cost Optimization

- Results are cached locally to avoid re-analysis
- Implement rate limiting on API calls
- Use GPT-4 Turbo for faster processing
- Stream responses for better UX

## Future Enhancements

- [ ] Web UI for interactive exploration
- [ ] Support for more languages (Go, Rust, C++)
- [ ] Real-time code analysis as files are uploaded
- [ ] Export reports (PDF, Markdown)
- [ ] Team collaboration features
- [ ] Integration with GitHub/GitLab
- [ ] API documentation generation

## License

MIT

## Contributing

Contributions welcome! Please create an issue or PR.

---

Built with ❤️ for developers joining legacy codebases
