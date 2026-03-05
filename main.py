import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def document_code(file_path):
    # 1. Read the code
    with open(file_path, "r",encoding='utf-8') as f:
        code_content = f.read()

    # 2. The High-Level Prompt
    # Note: We use triple quotes for the prompt to keep it readable
    prompt = f"""
    You are a Staff Technical Writer. Analyze the provided Python code and generate a high-quality Markdown README.
    
    Structure the response exactly as follows:
    #  Module Overview
    (A concise explanation of the code's purpose)

    ##  Architecture & Logic
    (Explain how the classes and functions interact)

    ##  API Reference
    | Entity | Type | Description |
    | :--- | :--- | :--- |
    (List functions and classes here)

    ##  Logic Flow (Mermaid)
    ```mermaid
    (Generate a Mermaid.js flowchart representing the code logic)
    ```

    CODE TO ANALYZE:
    {code_content}
    """

    print(f" Analyzing {file_path}...")
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text

if __name__ == "__main__":
    doc_output = document_code("sample_code.py")
    
    # Save the output to a file
    with open("GENERATED_DOCS.md", "w") as f:
        f.write(doc_output)
    
    print("✨ Documentation generated! Open 'GENERATED_DOCS.md' to see the result.")