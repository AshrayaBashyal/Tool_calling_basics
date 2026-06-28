import json
from tool_schema import tools
from config import client
from dispacher import available_tools


messages = [
    {
        "role" : "user",
        "content" : "what is 77+ 23"
    }
]

response = client.chat.completions.create(
    model= "llama-3.3-70b-versatile",
    messages=messages,
    tools=tools
)

assistant_message = response.choices[0].message

if assistant_message.tool_calls :

    print("\nx=x=x===>LLM Tool Call Detected<===x=x=x\n")
    print(f"Tool to invoke: {assistant_message.tool_calls[0].function.name}")
    print(f"Arguments sent by model: {assistant_message.tool_calls[0].function.arguments}")
    print("\n\n")

    messages.append(assistant_message)

    tool_call = assistant_message.tool_calls[0]       # for tool_call in assistant_message.tool_calls:   for multiple tools
    tool_name = tool_call.function.name

    tool = available_tools[tool_name]
    args = json.loads(tool_call.function.arguments)

    result = tool(**args)

    messages.append(
        {
            "role" : "tool",
            "tool_call_id" : tool_call.id,
            "content" : str(result)
        }
    )

    final_message = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages = messages 
    )

    print(final_message.choices[0].message.content)

else:
    print(assistant_message.content)