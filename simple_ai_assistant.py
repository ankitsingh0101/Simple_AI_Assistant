from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
from utilities.utilities import log
import json
import os


load_dotenv() #by default it will look for .env file in the current directory


client = OpenAI(
    base_url=os.getenv("Base_URL"),
    api_key=os.getenv("API_KEY")
)

# add memory to the assistant
messages = []

#Safety limit : the max num of model rounds for ONE user queston.
MAX_STEPS = 5

#System prompt to set the behavior of the assistant
messages.append(
    {
    "role": "system",
    "content": (
            "You are a helpful assistant. "
            "You can answer ANY general question yourself."
            "Only call a tool if the user asks for time, weather, or their city. "
            "Keep answers under 20 words."
        )
    }
)


while True:

    user_input = input("\n🧑 ANK:")

    if user_input.lower() in ["exit", "quit","bye","goodbye"]:
        print("Exiting the assistant. Goodbye!")
        break

    messages.append(
        {
            "role": "user", 
            "content": user_input
        }
    )


    # messages.append(
    #     {
    #         "role": "assistant",
    #         "content": response.choices[0].message.content
    #     }
    # )


    # # print("LLM Response:")
    # print("Assistant: " + response.choices[0].message.content)  # print(response)
    # # Ollama -> JSON | OpenAI -> Python Object(ChatCompletion)
    # # print(response.choices[0].message.role)



    # print("Assistant(raw): " + str(response))
    # if msg.tool_calls:

    # while True:

    for step in range(MAX_STEPS):
        response=client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",   # model decides: tool or normal answer
                # messages=[
                #     {
                #         "role":"user",
                #         "content":user_input
                #     }
                # ]
        )

        msg=response.choices[0].message

        if not msg.tool_calls:
            break

        log(f"Step {step+1}:  model requested {len(msg.tool_calls)} tool calls")

        messages.append(msg) 

        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = {}

            try:
                func_args = json.loads(tool_call.function.arguments or "{}")
                log(f"🔧 {func_name}({func_args})")
                fn=FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
                result=fn(**func_args)

            except Exception as e:
                result = f"Error while calling function '{func_name}': {e}"

            log(f"   ↳ {result}")

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(result),
                }
            )

        # #2nd call to the LLM API
        # response=client.chat.completions.create(
        #     model=os.getenv("MODEL"),
        #     messages=messages,
        # )
        # msg=response.choices[0].message

    else:
        #Ran out of steps, The model never gives the final answer.
        fallback="Sorry, I couldn't provide a final answer within the allowed steps."
        messages.append(
            {
                "role": "assistant",
                "content": fallback
            }
        )
        print("🤖 Assistant: " + fallback)
        continue


    messages.append(
        {
            "role": "assistant",
            "content": msg.content
        }
    )

    print("🤖 Assistant: " + (msg.content or ""))  # print(response)

