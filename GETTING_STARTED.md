# AI Codebase Explainer - Getting Started

## Project Setup

You've successfully created the AI Codebase Explainer project! Here's how to get started.

## Backend Setup

### 1. Create Python Virtual Environment
```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the project root:
```bash
cp ../.env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
OPENAI_MODEL=gpt-4
FLASK_PORT=5000
FLASK_DEBUG=True
```

### 4. Run Flask Server
```bash
python main.py
```

The backend API will run on `http://localhost:5000`

## Frontend Setup

### 1. Install Dependencies
```bash
cd frontend
npm install
```

### 2. Start Development Server
```bash
npm start
```

The frontend will run on `http://localhost:3000`

## Testing the Application

1. Open http://localhost:3000 in your browser
2. Upload a Python, JavaScript, or Java file
3. The system will analyze it and show:
   - Architecture overview
   - Module dependencies
   - Code structure and exports/imports

## Project Structure

```
ai-codebase-explainer/
├── backend/
│   ├── parsers/          # Language-specific code parsers
│   ├── models/           # Data models
│   ├── services/         # OpenAI integration & analysis
│   ├── routes/           # API endpoints
│   ├── main.py           # Flask app entry point
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── services/     # API client
│   │   └── App.js
│   └── package.json
├── .env.example
└── README.md
```

## API Endpoints

### POST /api/upload
Upload files for analysis

**Request:**
```bash
curl -X POST -F "files=@file.py" http://localhost:5000/api/upload
```

**Response:**
```json
{
  "analysis_id": "uuid-123",
  "status": "completed",
  "modules_analyzed": 5,
  "uploaded_files": 1
}
```

### GET /api/analyze/<analysis_id>
Get detailed analysis

```bash
curl http://localhost:5000/api/analyze/uuid-123
```

### GET /api/results/<analysis_id>
Get formatted results

```bash
curl http://localhost:5000/api/results/uuid-123
```

## Next Steps

1. ✅ Set up backend Python environment
2. ✅ Set up frontend Node environment
3. Test with sample codebases
4. Customize prompts for your use case
5. Deploy to production

## Troubleshooting

### OpenAI API Errors
- Check your API key is correct in `.env`
- Ensure you have API credits
- Check OpenAI API status

### CORS Errors
- Backend CORS is already enabled
- Ensure both servers are running
- Check API_URL in frontend

### Port Already in Use
- Change `FLASK_PORT` in `.env`
- Change npm start port: `PORT=3001 npm start`

## Support

For issues or questions, refer to the main README.md

Happy coding! 🚀
