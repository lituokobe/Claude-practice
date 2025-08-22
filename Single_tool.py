import anthropic
import os
api_key = os.getenv("ATHROPIC_API")

client = anthropic.Anthropic(
    api_key = api_key
)

# message = client.messages.create(
#     model = 'claude-3-haiku-20240307',
#     max_tokens = 1024,
#     messages = [
#         {
#             "role":"user",
#             "content":"What is 345 multiplies 2043?"
#             # the model gives result of 705285, which is wrong.
#         }
#     ]
# )
# print(message.content[0].text)

def calculator (operation, operant1, operant2):
    if operation == "add":
        return operant1 + operant2
    elif operation == "subtract":
        return operant1 - operant2
    elif operation == "multiply":
        return operant1 * operant2
    elif operation == "divide":
        if operant2 == 0:
            raise ZeroDivisionError
        return operant1 / operant2
    else:
        raise ValueError("Invalid operation: {operation}")

# print(calculator("multiply", 345, 2043))
# This will yield the correct result which is 704835

# Define the tool to use
calculator_tool = {
    "name": "calculator",
    "description": "a tool to execute add, subtract, multiply and divide of 2 numbers",
    "input_schema" : {
        "type" : "object",
        "properties" : {
            "operation" : {
                "type" : "string",
                "enum" : ["add", "subtract", "multiply", "divide"],
                "description" : "Operation to execute",
            },
            "operant1" : {
                "type" : "number",
                "description" : "First number in the operation",
            },
            "operant2" : {
                "type" : "number",
                "description" : "Second number in the operation",
            }
        },
        "required" : ["operation", "operant1", "operant2"],
    }
}

messages = [
        {
            "role":"user",
            # "content":"There are 345 buildings in the city, each building has 2043 residents living inside on average, how many residents in the city?",
            # "content" : "I have 80 dollars, and I spend 46.5 dollars of buying groceries in the supermarket, how much do I have now?",
            # "content" : "What is today's date?",
            # "content" : "Can you refine this sentence: Jessica couldn't find a good job as she didn't receive a good eduction. That's why she decides to apply for a college."
            "content" : "Translate English to Chinese: The easiest way to deliver the job is to use best practice to solve the biggest challenge. "
            # "content":"What's the color of the sky?"
        }
]

response = client.messages.create(
    model = 'claude-3-haiku-20240307',
    system = "You have access to a tool named 'calculator' that performs add, subtract, multiply, and divide on two numbers. If the user asks a question involving a calculation between two numbers, respond by calling the tool with the appropriate arguments. Otherwise, reply normally.",
    messages = messages,
    max_tokens=1024,
    tools = [calculator_tool],
)

# print(response) # the response now will show that the model knows to use a tool for calculation. But it will stop here without proceeding to execute.

if response.stop_reason == "tool_use":
    messages.append({'role' : 'assistant', 'content' : response.content})
    tool_use = response.content[-1]
    tool_name = tool_use.name
    tool_input = tool_use.input

    if tool_name == "calculator":
        print("Claude will use calculator tool.")
        operation = tool_input['operation']
        operant1 = tool_input['operant1']
        operant2 = tool_input['operant2']

        try:
            result = calculator(operation, operant1, operant2)
            print(f"calculation result: {result}")
            tool_response = {
                'role' : 'user',
                'content' : [
                    {
                        'type':'tool_result',
                        'tool_use_id':tool_use.id,
                        'content':'result: ' + str(result)
                    }
                ]
            }

            messages.append(tool_response)

            response = client.messages.create(
                model = 'claude-3-haiku-20240307',
                messages = messages,
                max_tokens = 1024,
                tools = [calculator_tool],
            )

            print("Claude final reply: ")
            print(response.content[0].text)

        except ValueError as e:
            print(f"ValueError: {e}")

elif response.stop_reason == "end_turn":
    print("Claude didn't use tool.")
    print(f"Claude: {response.content[0].text}")