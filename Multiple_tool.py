import os
import anthropic
from datetime import datetime
api_key = os.getenv("ATHROPIC_API")


# 1. define the tools
def get_current_date():
    return datetime.now().strftime('%Y-%m-%d')


def add_one_year(date_str):
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        next_year_date = date_obj.replace(year=date_obj.year + 1)
    except ValueError:
        next_year_date = date_obj.replace(year=date_obj.year + 1, day=28)
    return next_year_date.strftime('%Y-%m-%d')


# 2. Define the tool list
tools = [
    {
        "name": "get_current_date",
        "description": "Obtain current date, format of returned data is Y-m-d string",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        },
    },
    {
        "name": "add_one_year",
        "description": "Bsed on input string of date, convert to Y-m-d format first, then add one year and return.",
        "input_schema": {
            "type": "object",
            "properties": {
                "date_str": {"type": "string", "description": "input string of date, format is Y-m-d"}
            },
            "required": ["date_str"]
        },
    }
]

# 3. Create Anthropoc client
client = anthropic.Anthropic(api_key=api_key)


# 4. 定义处理提问的主函数
def answer_question(question):
    system_prompt = """
    You are a smart assistant that can call tools based on needs. 
    Call the tool only when the question needs date information, otherwise don't call the tools.
    When there is question about date:
    - if you need current date, call the tool of get_current_date
    - if you already know the date date, call the tool of add_one_year
    When calling the tool, follow the step by step inference till you have the final answer.
    """

    messages = [{"role": "user", "content": question}]

    while True:
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            system=system_prompt,
            messages=messages,
            max_tokens=400,
            tools=tools
        )

        print(f"\nClaude reply: {response}")

        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "tool_use":
            tool_use = response.content[-1]
            tool_name = tool_use.name
            tool_input = tool_use.input
            tool_use_id = tool_use.id

            print(f"Claude will call the tool: {tool_name}，input parameters: {tool_input}")

            if tool_name == "get_current_date":
                result = get_current_date()
            elif tool_name == "add_one_year":
                result = add_one_year(tool_input["date_str"])
            else:
                result = "unknown tool"

            tool_result_message = {
                "role": "user",
                "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": tool_use_id,
                        "content": f"{result}"
                    }
                ]
            }

            messages.append(tool_result_message)

        else:
            print("\nClaude final reply:")
            print(response.content[0].text)
            break


# 5. testing
if __name__ == "__main__":
    # answer_question("Please let me know today's date, and what's date if the year plus one?")
    answer_question("What is ocean's color")
