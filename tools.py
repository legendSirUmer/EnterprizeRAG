

def get_weather(city: str):
    return f"The weather in {city} is sunny."

def open_notepad():
    import subprocess
    subprocess.Popen("notepad.exe")
    return "Notepad opened."


def get_time():
    from datetime import datetime
    return datetime.now().strftime("%H:%M:%S")

# tools = [
#     {
#         "type": "function",
#         "function": {
#             "name": "get_weather",
#             "description": "Get the weather for a city",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "city": {
#                         "type": "string",
#                         "description": "City name"
#                     }
#                 },
#                 "required": ["city"]
#             }
#         }
#     }
# ]