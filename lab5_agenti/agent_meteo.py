import json
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def calculate(expression):
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {str(e)}"

def get_weather(location):
    loc = location.lower()
    if "bucuresti" in loc:
        return "Vremea în București: 22°C, Cer senin, Vânt 10 km/h."
    elif "cluj" in loc:
        return "Vremea în Cluj-Napoca: 18°C, Ploaie slabă, Vânt 15 km/h."
    else:
        return f"Vremea în {location}: 20°C, Parțial noros."

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluează o expresie aritmetică matematică.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "Expresia matematică, ex: '123 * 456'"}
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Preia starea vremii curente pentru o locație / oraș specificat.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string", "description": "Numele orașului, ex: 'București'"}
                },
                "required": ["location"],
            },
        },
    }
]

messages = [
    {"role": "system", "content": "You are a helpful assistant. You MUST use the provided tools to answer math operations or weather inquiries. Do not guess the weather or big math results."}
]

print("=== Agent AI Meteo & Math pornit (Scrie 'iesire' pentru a inchide) ===")

while True:
    user_input = input("\nTu: ")
    if user_input.lower() in ['iesire', 'exit', 'quit']:
        break
        
    messages.append({"role": "user", "content": user_input})
    
    # Primul apel către LLM
    response = client.chat.completions.create(
        model="mistral",
        messages=messages,
        tools=tools,
    )
    
    msg = response.choices[0].message
    
    # Verificăm dacă modelul vrea să apeleze o unealtă
    if msg.tool_calls:
        print(f"[Agentul folosește unelte... Appending {len(msg.tool_calls)} tool call(s)]")
        messages.append(msg) # Adăugăm răspunsul intermediar al modelului în istoric
        
        for tool_call in msg.tool_calls:
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            
            # Executăm local funcția cerută
            if function_name == "calculate":
                print(f" -> Executare locală `calculate` pentru: {arguments['expression']}")
                result = calculate(arguments["expression"])
            elif function_name == "get_weather":
                print(f" -> Executare locală `get_weather` pentru: {arguments['location']}")
                result = get_weather(arguments["location"])
            else:
                result = "Unealtă necunoscută."
                
            # Trimitem rezultatul înapoi la istoric
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })
            
        # Al doilea apel către LLM pentru a formula răspunsul final bazat pe datele primite
        final_response = client.chat.completions.create(
            model="mistral",
            messages=messages,
            tools=tools,
        )
        print(f"AI: {final_response.choices[0].message.content}")
        messages.append({"role": "assistant", "content": final_response.choices[0].message.content})
    else:
        print(f"AI (Plain Model): {msg.content}")
        messages.append({"role": "assistant", "content": msg.content})