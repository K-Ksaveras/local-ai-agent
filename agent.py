import json
import os
import requests

DATA_FILE = "data.json"

def load_storage():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"calendar": [], "notes": []}

def save_storage(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_calendar_item(task):
    data = load_storage()
    data["calendar"].append(task)
    save_storage(data)
    return f"Done! Added '{task}' to your calendar."

def get_calendar():
    data = load_storage()
    return f"Your current tasks: {data['calendar']}"

def call_llm(messages):
    url = "http://localhost:11434/api/chat"
    
    payload = {
        "model": "mistral:7b",
        "messages": messages,
        "stream": False
    }
    
    response = requests.post(url, json=payload)
    return response.json()['message']['content']

conversation_history = []

def chat_with_memory(user_input):
    global conversation_history
    
    conversation_history.append({
        "role": "user",
        "content": user_input
    })
    
    recent_history = conversation_history[-10:]
    
    response = call_llm(recent_history)
    
    conversation_history.append({
        "role": "assistant",
        "content": response
    })
    
    return response

def extract_task_with_llm(user_input):
    prompt = (
        f"Extract only the calendar event name from this sentence: '{user_input}'. "
        f"Return only the event name, nothing else. No punctuation, no explanation."
    )
    messages = [{"role": "user", "content": prompt}]
    clean_task = call_llm(messages).strip()
    return clean_task

def task_router(user_input):
    user_input_lower = user_input.lower()

    if "add" in user_input_lower and "calendar" in user_input_lower:
        task = extract_task_with_llm(user_input)
        return add_calendar_item(task)

    elif "show" in user_input_lower or "view" in user_input_lower:
        return get_calendar()

    else:
        return "CHAT_WITH_LLM"

def run_agent():
    print("Welcome to your personal AI agent! (Type 'exit' to stop.)")
    while True:
        user_msg = input("You: ")
        if user_msg.lower() == "exit": 
            break

        result = task_router(user_msg)

        if result == "CHAT_WITH_LLM":
            answer = chat_with_memory(user_msg)
            print(f"Agent: {answer}")
        else:
            conversation_history.append({"role": "user", "content": user_msg})
            conversation_history.append({"role": "assistant", "content": result})
            print(f"Agent: {result}")

if __name__ == "__main__":
    run_agent()
