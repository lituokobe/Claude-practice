# Claude API Practice with Python

This repository contains my personal practice using the Claude API in Python, focusing on tool integration and conversational memory. The model used throughout is `claude-3-haiku-20240307`, selected for its cost efficiency.

By default, the Claude model is language-aware but lacks built-in capabilities for external tasks. To extend its functionality, I’ve integrated custom tools that allow it to perform extra tasks in some of the practices.

## Project Overview

Each script demonstrates a specific capability or interaction pattern:

- **`Claude_chat_once.py`**  
  Sends a single message to the Claude agent and receives a direct reply. This is the simplest form of interaction.

- **`Claude_chat_with_history.py`**  
  Implements a basic chatbot with memory by maintaining a list of messages between the user and the model.

- **`Claude_image_analysis.py`**  
  Sends an image along with a description request to the Claude agent, demonstrating multimodal input handling.

- **`Single_tool.py`**  
  Defines a calculator tool that the model can invoke when needed. If the model decides to use the tool, the result is computed and passed back to the model to generate a final response.

- **`Multiple_tool.py`**  
  Introduces two logically related tools. The model autonomously decides whether to call them. Within a `while True` loop, the model continues invoking tools until no further calls are made. All messages are stored in a history list, which is then used to generate the final answer.

## Dependencies

- Python 3.8+
- Claude API access
- `anthropic` Python client (or compatible wrapper)

## Purpose

This project explores how to:
- Extend LLM capabilities using external tools
- Maintain conversational state across multiple turns
- Handle multimodal inputs
- Build agentic workflows with tool chaining

Feel free to fork, modify, or reach out if you’re exploring similar ideas.