# 🤖 GenAI Resume Analyzer

A production-ready AI-powered resume analysis tool that matches resumes against job descriptions using semantic similarity and provides detailed feedback.

## ✨ Features

- **PDF Resume Parsing**: Extracts text from PDF resumes using pdfplumber
- **Semantic Matching**: Uses OpenAI embeddings to calculate similarity scores
- **AI-Powered Analysis**: GPT-4o-mini provides detailed feedback and suggestions
- **Web Interface**: Beautiful Streamlit frontend for easy interaction
- **RESTful API**: FastAPI backend for programmatic access
- **Production Ready**: Free-tier friendly and deployment-ready

## 🏗️ Project Structure

```
resume_parser/
├── backend/
│   ├── main.py          # FastAPI application
│   └── analyzer.py      # Core analysis logic (PDF, Embeddings, LLM)
├── frontend.py          # Streamlit web interface
├── requirements.txt     # Python dependencies
├── samples/             # Sample resumes and job descriptions
├── DEPLOYMENT.md        # Deployment guide
└── README.md           # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/resume_parser.git
   cd resume_parser
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=your-openai-api-key-here
   ```

4. **Start the backend:**
   ```bash
   uvicorn backend.main:app --host 0.0.0.0 --port 8000
   ```

5. **Start the frontend (in a new terminal):**
   ```bash
   streamlit run frontend.py
   ```

6. **Open your browser:**
   Navigate to `http://localhost:8501`

## 📖 Usage

1. **Upload a Resume**: Select your resume in PDF format
2. **Paste Job Description**: Copy and paste the full job description text
3. **Analyze**: Click "Analyze Resume" to get:
   - Match score (0-100%)
   - Missing skills and keywords
   - Improvement suggestions
   - Human-readable explanation

## 🔧 API Endpoints

### Health Check
```
GET /health
```

### Analyze Resume
```
POST /analyze
Content-Type: multipart/form-data

Parameters:
- resume_pdf: PDF file
- job_description: Text string
```

**Response:**
```json
{
  "match_score": 85,
  "missing_skills": ["Python", "Docker"],
  "improvement_suggestions": [
    "Add Python projects to your experience section",
    "Highlight containerization experience"
  ],
  "human_explanation": "Your resume shows strong alignment..."
}
```

## 🛠️ Technology Stack

- **Backend**: FastAPI, Uvicorn
- **Frontend**: Streamlit
- **AI/ML**: OpenAI API (GPT-4o-mini, text-embedding-ada-002)
- **PDF Processing**: pdfplumber
- **Data Processing**: NumPy, Pydantic

## 📝 Configuration

The application uses the following models:
- **Embedding Model**: `text-embedding-ada-002` (fast and cost-effective)
- **LLM Model**: `gpt-4o-mini` (fast and reliable)

You can modify these in `backend/analyzer.py`.

## 🚢 Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions including:
- Local setup
- HuggingFace Spaces deployment
- Render/Railway deployment
- Environment variable configuration

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## ⚠️ Important Notes

- **API Key Security**: Never commit your `.env` file to version control
- **API Costs**: This tool uses OpenAI's API, which has usage costs
- **Rate Limits**: Be aware of OpenAI's rate limits for production use

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

Made with ❤️ using FastAPI, Streamlit, and OpenAI

