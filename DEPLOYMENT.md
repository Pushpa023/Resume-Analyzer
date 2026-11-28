# GenAI Resume Analyzer: Deployment Guide

This guide provides instructions for setting up and deploying the GenAI Resume Analyzer system, which consists of a FastAPI backend and a Streamlit frontend.

## 1. Project Structure

The project is structured as follows:

```
resume_analyzer/
├── backend/
│   ├── main.py             # FastAPI application
│   └── analyzer.py         # Core analysis logic (PDF, Embeddings, LLM)
├── frontend.py             # Streamlit application
├── requirements.txt        # Python dependencies
├── .env.example            # Example environment variables
└── DEPLOYMENT.md           # This guide
```

## 2. Local Setup and Testing

### Prerequisites

- Python 3.8+
- `pip`

### Steps

1.  **Navigate to the project directory:**
    ```bash
    cd resume_analyzer
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up Environment Variables:**
    Create a file named `.env` in the `resume_analyzer/` directory based on the `.env.example` file.
    
    **`.env.example`**
    ```
    # Required for the LLM and Embedding services
    OPENAI_API_KEY="YOUR_OPENAI_API_KEY_HERE"
    
    # Optional: For local development, set the backend URL
    # BACKEND_URL="http://127.0.0.1:8000"
    ```

4.  **Start the FastAPI Backend:**
    The backend must be running for the Streamlit app to function.
    ```bash
    uvicorn backend.main:app --host 0.0.0.0 --port 8000
    ```
    The API will be available at `http://0.0.0.0:8000`. You can check the health at `http://0.0.0.0:8000/health`.

5.  **Start the Streamlit Frontend:**
    Open a new terminal window and run:
    ```bash
    streamlit run frontend.py
    ```
    The Streamlit app will open in your browser, typically at `http://localhost:8501`.

## 3. Free-Tier Deployment (HuggingFace Spaces Example)

HuggingFace Spaces is an excellent free-tier option for deploying both FastAPI and Streamlit applications.

### A. Prepare the Project

1.  Ensure your `requirements.txt` is up-to-date.
2.  Create a file named `Procfile` in the root directory to define the startup commands.

### B. Deployment Files

**`requirements.txt`** (Already created)

**`Procfile`** (Create this file in the root `resume_analyzer/` directory)
```
web: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

**`app.py`** (Rename `frontend.py` to `app.py` for Streamlit's default behavior, or configure the Space to run `frontend.py`)

### C. HuggingFace Spaces Configuration

1.  **Create a new Space:** Go to HuggingFace Spaces and create a new Space.
2.  **Select SDK:** Choose **Streamlit**.
3.  **Environment Variables:** In the Space settings, add your `OPENAI_API_KEY` as a secret environment variable.
4.  **App File:** Ensure the main app file is set to `frontend.py` (or rename it to `app.py`).
5.  **Space Hardware:** Select a free CPU tier.

### D. Startup Command for Combined Deployment

For a single-container deployment on platforms like Render or Railway, you can use a single startup script to run both the backend and frontend. However, for Streamlit/FastAPI separation on free tiers, it's often better to deploy them as separate services or use a platform that supports multi-process execution (like a custom Docker image).

**Recommended for Streamlit Spaces:**

Since Streamlit Spaces is designed for a single Streamlit app, the most common pattern is to have the Streamlit app call an external, separately deployed FastAPI service.

1.  **Deploy FastAPI (e.g., on Render):**
    -   Use the `Procfile` command: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`
    -   Get the public URL (e.g., `https://my-analyzer-api.onrender.com`).

2.  **Deploy Streamlit (e.g., on HuggingFace Spaces):**
    -   Update `frontend.py`'s `BACKEND_URL` to the public URL from step 1.
    -   Deploy `frontend.py` as the main app.

## 4. Environment Variable Handling

The application uses `python-dotenv` for local development, which loads the `OPENAI_API_KEY` from the `.env` file.

In production environments (like Render, Railway, or HuggingFace Spaces), the environment variables are automatically injected by the platform. The `analyzer.py` and `main.py` files are configured to read the `OPENAI_API_KEY` directly from `os.environ`.

## 5. Key Startup Commands

| Component | Command | Purpose |
| :--- | :--- | :--- |
| **Backend (Local)** | `uvicorn backend.main:app --host 0.0.0.0 --port 8000` | Starts the FastAPI server locally. |
| **Frontend (Local)** | `streamlit run frontend.py` | Starts the Streamlit web interface locally. |
| **Backend (Prod)** | `uvicorn backend.main:app --host 0.0.0.0 --port $PORT` | Production startup command for most PaaS (e.g., Render). |
| **Frontend (Prod)** | `streamlit run frontend.py --server.port $PORT` | Production startup command for Streamlit PaaS (e.g., HuggingFace Spaces). |
