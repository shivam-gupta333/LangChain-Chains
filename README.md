# Langchain Chain Examples

This repository contains examples of different types of Langchain chains using `ChatGroq` and `langchain-core`.

## Project Structure

- **`simple_chain.py`**: A basic linear chain that takes a topic and generates 5 facts about it.
- **`sequential_chain.py`**: Demonstrates a sequential chain where the output of one chain (a description) is used as input for the next (a summary).
- **`parallel_chain.py`**: Shows how to run multiple chains in parallel (generating a description and quiz questions simultaneously) and then merge the results.
- **`conditional_chain.py`**: Implements conditional logic. It first classifies user feedback as "positive" or "negative" and then routes the flow to the appropriate response chain.

## Prerequisites

- Python 3.8+
- [Groq API Key](https://console.groq.com/)

## Installation

1.  Clone the repository.
2.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3.  Create a `.env` file and add your Groq API key:

    ```env
    GROQ_API_KEY=your_api_key_here
    ```

## Usage

Run any of the scripts using Python:

```bash
python simple_chain.py
python sequential_chain.py
python parallel_chain.py
python conditional_chain.py
```
