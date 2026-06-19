import json
import subprocess
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def run_todo_app(action, task_title=None, due_date=None):
    cmd = ["python", "todo.py"]
    if action == "add":
        cmd.extend(["add-task", task_title or "Task fara titlu", due_date or "25-12-2026"])
    elif action == "list":
        cmd.append("list-tasks")
    
    try:
        print(f"\n[SISTEM] -> Executare comandă terminal: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return f"Eroare la rularea todo.py: {str(e)}"

todo_tools = [
    {
        "type": "function",
        "function": {
            "name": "manage_todo",
            "description": "Rulează aplicația TO-DO pentru a adăuga ('add') sau a lista ('list') task-uri.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string", 
                        "enum": ["add", "list"],
                        "description": "Tipul de acțiune: 'add' sau 'list'."
                    },
                    "task_title": {
                        "type": "string", 
                        "description": "Titlul task-ului."
                    },
                    "due_date": {
                        "type": "string", 
                        "description": "Data limită în format DD-MM-YYYY."
                    }
                },
                "required": ["action"],
            },
        },
    }
]

messages = [
    {
        "role": "system", 
        "content": "You are a strict backend connector for a todo app. You must call the `manage_todo` function. Today's date is June 19, 2026. If the user doesn't specify a date, use '25-06-2026'."
    }
]

print("=== Agent TO-DO Scheduler (Versiune ultra-stabilă) ===")

while True:
    user_input = input("\nComandă text: ")
    if user_input.lower() in ['exit', 'iesire']:
        break
        
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="mistral",
        messages=messages,
        tools=todo_tools,
    )
    
    msg = response.choices[0].message
    
    # 1. Cazul ideal: Modelul apelează unealta nativ
    if msg.tool_calls:
        messages.append(msg)
        for tool_call in msg.tool_calls:
            if tool_call.function.name == "manage_todo":
                args = json.loads(tool_call.function.arguments)
                res = run_todo_app(args.get("action"), args.get("task_title"), args.get("due_date"))
                print(f"Rezultat todo.py:\n{res}")
                
    # 2. Cazul de Fallback (Salvarea pentru Mistral): A scris JSON direct în textul simplu
    elif msg.content and ("manage_todo" in msg.content or '"action"' in msg.content):
        try:
            # Curățăm textul în caz că a pus paranteze pătrate textuale
            clean_content = msg.content.strip()
            if clean_content.startswith("[") and clean_content.endswith("]"):
                data = json.loads(clean_content)[0]
            else:
                data = json.loads(clean_content)
            
            # Extragem argumentele din structura textului trimis de el
            args = data.get("arguments", data)
            action = args.get("action")
            title = args.get("task_title") or args.get("title")
            date = args.get("due_date")
            
            res = run_todo_app(action, title, date)
            print(f"Rezultat todo.py (Prins prin Fallback):\n{res}")
        except Exception:
            print(f"AI Response: {msg.content}")
            
    else:
        print(f"AI Response: {msg.content}")