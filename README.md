# 🌦️ Weather AI Agent

An AI-powered Weather Agent built using LangChain and OpenRouter (DeepSeek) that provides live weather information for different cities using a custom weather tool. The project is integrated with **FastAPI** to expose the AI agent through REST API endpoints.

## 🚀 Features

- Fetches live weather information for different cities.
- Uses a custom LangChain tool (`get_weather`).
- Integrates an LLM through OpenRouter (DeepSeek).
- Retrieves weather information using external Weather APIs.
- Provides weather responses through a conversational AI agent.
- Integrates LangChain Agent with FastAPI.
- Exposes REST API endpoints for weather queries.
- Provides interactive API documentation using Swagger UI.

## 🛠️ Technologies Used

- Python
- LangChain
- OpenRouter
- DeepSeek LLM
- FastAPI
- Uvicorn
- Weather API
- Requests
- Python-dotenv

## 📁 Project Structure

```text
Weather_AI_Agent/
│
├── agent.py
│
├── main.py
│
├── Custom_tool/
│   ├── __init__.py
│   └── tool.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Weather_AI_Agent
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project directory:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Add your weather API key too if your custom weather tool requires one.

**Never share your API keys publicly or upload your `.env` file to GitHub.**

## ▶️ Run the Project

Start the FastAPI server using:

```bash
uvicorn main:app --reload
```

The server will run at:

```text
http://127.0.0.1:8000
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the API is running. |
| POST | `/chat` | Sends a weather query to the AI agent. |

### Example API Request

**POST `/chat`**

Request Body:

```json
{
    "question": "What is the current weather in Hyderabad?"
}
```

The AI agent processes the question, calls the custom weather tool and returns the weather information.

## 📖 API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open the following URL after starting the server:

```text
http://127.0.0.1:8000/docs
```

You can test the weather endpoints directly from the browser.

## 🎯 Learning Outcomes

- Understanding LangChain Agents.
- Creating and integrating custom tools.
- Connecting LLMs using OpenRouter.
- Working with external Weather APIs.
- Building REST APIs using FastAPI.
- Integrating AI agents with backend applications.
- Testing APIs using Swagger UI.

## 👩‍💻 Author

Developed as part of my Generative AI learning journey.

Exploring LangChain, LLMs, Custom Tools, AI Agents and FastAPI.