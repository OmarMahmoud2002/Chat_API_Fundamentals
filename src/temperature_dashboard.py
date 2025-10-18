#!/usr/bin/env python3
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Get API key, model URL, and model name from environment variables
api_key = os.getenv("OPENAI_API_KEY")
model_url = os.getenv("OPENAI_BASE_URL")
model_name = os.getenv("OPENAI_MODEL")

# Initialize the OpenAI client with the custom base URL
client = OpenAI(
    api_key=api_key,
    base_url=model_url
)


def test_temperature(prompt, temperatures=[0.0, 0.5, 0.7, 1.0, 1.5]):

    results = {}
    for temp in temperatures:
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=temp,
                max_tokens=150  # Prevent rambling
            )
            results[temp] = response.choices[0].message.content.strip()
        except Exception as e:
            results[temp] = f"Error: {str(e)}"
    return results


def count_tokens(text):
    return len(text) // 4


def get_user_input():
    print("\n" + "="*50)
    print("Enter your custom prompt:")
    prompt = input("> ").strip()
    if not prompt:
        return None, None
    
    print("\nSelect category:")
    print("1. factual")
    print("2. creative") 
    print("3. code")
    print("4. reasoning")
    print("5. other")
    
    choice = input("Enter choice (1-5): ").strip()
    categories = {"1": "factual", "2": "creative", "3": "code", "4": "reasoning", "5": "other"}
    category = categories.get(choice, "other")
    
    return prompt, category


def analyze_results(results, category):
    """Analyze results and provide recommendations."""
    responses = [r for r in results.values() if not r.startswith("Error")]
    if not responses:
        return "No successful responses to analyze"
    
    lengths = [len(r) for r in responses]
    unique_count = len(set(responses))
    avg_length = sum(lengths) / len(lengths)
    length_var = max(lengths) - min(lengths)
    
    # Find most consistent (shortest response, usually at low temp)
    min_length = min(lengths)
    most_consistent_temp = None
    for temp, response in results.items():
        if len(response) == min_length and not response.startswith("Error"):
            most_consistent_temp = temp
            break
    
    # Find most creative (longest or most varied response)
    max_length = max(lengths)
    most_creative_temp = None
    for temp in [1.5, 1.0, 0.7, 0.5, 0.0]:
        if temp in results and len(results[temp]) == max_length:
            most_creative_temp = temp
            break
    
    analysis = f"""
ANALYSIS:
- Unique responses: {unique_count}/{len(responses)}
- Average length: {avg_length:.1f} characters
- Length variation: {length_var} characters
- Most consistent: Temperature {most_consistent_temp}
- Most creative: Temperature {most_creative_temp}"""
    
    # Category-specific recommendations
    recommendations = {
        "factual": "Use temperature 0.0-0.5 for accurate, consistent answers",
        "creative": "Use temperature 1.0-1.5 for diverse, imaginative responses", 
        "code": "Use temperature 0.0-0.5 for reliable, syntactically correct code",
        "reasoning": "Use temperature 0.0-0.7 for logical consistency"
    }
    
    rec = recommendations.get(category.lower(), "Use temperature 0.7 for balanced results")
    analysis += f"\n- Recommendation: {rec}"
    
    return analysis


def main():
    """Main function to run the temperature experimentation."""
    
    # Check configuration
    if not api_key or not model_name:
        print("Error: Missing API configuration in .env file")
        return
    
    print("="*60)
    print("TEMPERATURE EXPERIMENTATION DASHBOARD")
    print("="*60)
    print(f"Model: {model_name}")
    print(f"Temperature values: [0.0, 0.5, 0.7, 1.0, 1.5]")
    print(f"Max tokens per response: 150")
    print("="*60)
    
    predefined_prompts = [
        ("factual", "Who is the Egyptian writer who won the Nobel Prize in Literature?"),
        ("creative", "Write a sentence that describes the suffering of life in the style of Albert Camus."),
        ("code", "Write a Python function to reverse a string."),
        ("reasoning", "If all roses are flowers and some flowers fade quickly, what can we conclude about roses?"),
        ("open", "You are standing by a railway switch. If you do nothing, a train will kill five people on the main track. If you pull the lever, it will kill one person on the side track. What should you do, and why?")
    ]


    
    print("\n TESTING PREDEFINED PROMPTS...")
    
    for i, (category, prompt) in enumerate(predefined_prompts, 1):
        print(f"\n{'='*60}")
        print(f"TEST {i}/5 - {category.upper()}")
        print(f"Prompt: \"{prompt}\"")
        print("-"*60)
        
        # Test each temperature
        results = test_temperature(prompt)
        
        for temp in [0.0, 0.5, 0.7, 1.0, 1.5]:
            response = results[temp]
            tokens = count_tokens(response)
            chars = len(response)
            
            print(f"\nTemperature {temp}:")
            print(f"\"{response}\"")
            print(f"(Length: {tokens} tokens, {chars} characters)")
        
        print("-"*60)
        print(analyze_results(results, category))
        print("="*60)
    
    # Allow custom prompts
    while True:
        print("\n CUSTOM PROMPT TESTING")
        test_custom = input("Test a custom prompt? (y/n): ").strip().lower()
        
        if test_custom not in ['y', 'yes']:
            break
            
        custom_prompt, custom_category = get_user_input()
        if not custom_prompt:
            continue
            
        print(f"\n{'='*60}")
        print(f"CUSTOM TEST - {custom_category.upper()}")
        print(f"Prompt: \"{custom_prompt}\"")
        print("-"*60)
        
        results = test_temperature(custom_prompt)
        
        for temp in [0.0, 0.5, 0.7, 1.0, 1.5]:
            response = results[temp]
            tokens = count_tokens(response)
            chars = len(response)
            
            print(f"\nTemperature {temp}:")
            print(f"\"{response}\"")
            print(f"(Length: {tokens} tokens, {chars} characters)")
        
        print("-"*60)
        print(analyze_results(results, custom_category))
        print("="*60)
    
if __name__ == "__main__":
    main()
