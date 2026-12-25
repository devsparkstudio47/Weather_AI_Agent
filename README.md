🌦️ Weather AI Agent

An AI-powered Weather Agent built using LangChain and OpenRouter that provides live weather information for different cities using a custom weather tool.

🚀 Features

- Fetches live weather information for different cities.
- Uses a custom LangChain tool ("get_weather").
- Integrates an LLM through OpenRouter (DeepSeek).
- Retrieves city coordinates using Open-Meteo Geocoding API.
- Fetches weather and temperature data using Open-Meteo Forecast API.
- Provides weather responses through a conversational AI agent.

🛠️ Technologies Used

- Python
- LangChain
- OpenRouter
- DeepSeek LLM
- Open-Meteo API
- Requests
- Python-dotenv

📁 Project Structure

Weather_AI_Agent/
│
├── agent.py
├── Custom_tool/
│   ├── __init__.py
│   └── tool.py
├── .env
├── .gitignore
└── README.md

⚙️ Installation

1. Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project folder:

cd Weather_AI_Agent

3. Create a virtual environment:

python -m venv venv

4. Activate the environment:

venv\Scripts\activate

5. Install dependencies:

pip install -U langchain langchain-openai requests python-dotenv

🔑 Environment Variables

Create a ".env" file in the project directory:

OPENROUTER_API_KEY=your_api_key_here

Never share your API key publicly.

▶️ Run the Project

python agent.py

Enter a city name and get its current weather information through the AI agent.

🎯 Learning Outcomes

- Understanding LangChain Agents.
- Creating and integrating custom tools.
- Connecting LLMs using OpenRouter.
- Working with external weather APIs.
- Building practical AI-powered applications.

👩‍💻 Author

Developed as part of my Generative AI learning journey.

Exploring LangChain, LLMs, Custom Tools and AI Agents.