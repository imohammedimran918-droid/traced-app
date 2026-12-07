
from langchain_ollama import ChatOllama

# Initialize Qwen 2.5 model
llm = ChatOllama(
    model="qwen2.5:latest",
    temperature=0
)

# Three different prompts
prompts = [
    "What is Artificial Intelligence? Explain simply.",
    "What is LangChain and why is it useful?",
    "Explain how AI automation helps businesses."
]

# Execute prompts
for i, prompt in enumerate(prompts, start=1):

    print(f"\n========== RUN {i} ==========")
    print(f"Prompt: {prompt}")

    response = llm.invoke(prompt)

    print(f"\nAI Response:\n{response.content}")

    print("\nToken Usage:")
    print(response.usage_metadata)

print("\nAll three prompts executed successfully!")
