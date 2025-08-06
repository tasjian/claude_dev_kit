
from prompts.test_prompts import test_prompt

prompts = [
    "Explain quantum computing in simple terms.",
    "Give me three startup ideas using AI and education.",
    "Write a haiku about winter."
]

def evaluate_prompts():
    results = []
    for prompt in prompts:
        response = test_prompt(prompt)
        score = len(response.split())  # crude metric: word count
        results.append({"prompt": prompt, "response": response, "score": score})
    return results

if __name__ == "__main__":
    results = evaluate_prompts()
    for r in results:
        print(f"Prompt: {r['prompt']}")
        print(f"Score: {r['score']}")
        print(f"Response: {r['response']}")
        print("-" * 40)
