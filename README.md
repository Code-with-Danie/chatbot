Project Overview
The AI Study Bot is a conversational assistant that helps students ask academic questions and receive intelligent, relevant answers. Unlike a simple Q&A tool, this bot remembers previous conversations through database-backed memory, making interactions feel natural and continuous across sessions.
FastAPI; using LangChain; the Memory Layer persists and retrieves conversation history from MongoDB; and the AI Layer uses Groq's fast inference engine to generate responses.
Core Features: The bot connects to Groq's LLM via LangChain for fast, high-quality academic responses. It exposes a clean RESTful API through FastAPI. A specialized system prompt guides the bot to assist only with academic and learning-related topics. The application is deployed on Render with environment-based configuration for security.

Explanation of Memory Implementation
Without memory, every message would be treated independently — the bot would forget what was discussed just one message ago. The Study Bot solves this with a MongoDB-backed conversation history system tied to a session_id.
Here is how it works step by step:
The user sends a message via the /chat endpoint along with their user_id.
The system fetches all previous messages for that user_id from MongoDB.
Retrieved messages are formatted into a conversation history list for the LLM.
The LLM receives the full conversation context along with the new user message.
Both the user message and the bot's response are saved to MongoDB for future turns.
The bot's reply is returned to the user via the API.
Each conversation turn is stored as a MongoDB document like this:
{
  "user_id": "user_123",
  "role": "user",
  "content": "What is Newton's second law of motion?",
  "timestamp": "2024-01-15T10:30:00Z"
}
The user_id is a unique identifier that groups related messages together, allowing multiple users to interact simultaneously without their conversations mixing. When building context for the LLM, the system retrieves the last 10 messages (configurable) to stay within token limits while preserving recent context.

PDF/Document link: https://docs.google.com/document/d/1QbkygMNgCMSCzMRQRiSPafSBwSUBOrYPlJc1WVHrIfA/edit?usp=sharing
Deployment link:https://studybot-ce8y.onrender.com
