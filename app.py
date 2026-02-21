import os                      #imports operating sysytem to access environment variables
from dotenv import load_dotenv    #loads data from .env file to environment variables
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pymongo import MongoClient
from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel    #maintain structure of the question from the user

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
mongodb_uri= os.getenv("MONGODB_URI")

client = MongoClient(mongodb_uri)
db = client["Chat"]
collection = db["users"]

app = FastAPI()
class ChatRequest(BaseModel):
    user_id: str
    question: str

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,

    )
prompts = ChatPromptTemplate.from_messages([
    ("system", "AI-powered chatbot that helps users ask questions related to study topics and doesnt answer questions that are not related to study topics. Always provide accurate and helpful information based on the user's question and chat history."),
    ("placeholder", "{history}"),
    ("human", "{question}") 
]) 

llm = ChatGroq(api_key=groq_api_key, model="openai/gpt-oss-20b")
chain = prompts | llm
user_id = "user123"

def get_chat_history(user_id):
    chats = collection.find({"user_id": user_id}).sort("timestamp", 1)
    history = []
    for chat in chats:
        history.append((chat["role"], chat["message"]))
    return history


@app.get("/")
def home():
    return {"message": "Welcome to the Study Bot API! Use the /chat endpoint to interact with the chatbot."}

@app.post("/chat")
def chat(request: ChatRequest):
    history = get_chat_history(request.user_id)
    response = chain.invoke({"question": request.question, "history": history})

    collection.insert_one({
        "user_id": request.user_id,
        "role": "user",
        "message": request.question,
        "timestamp": datetime.utcnow()
    })
    
    collection.insert_one({
        "user_id": request.user_id,
        "role": "assistant",
        "message": response.content,
        "timestamp": datetime.utcnow()
    })
    return {"response": response.content}

    
