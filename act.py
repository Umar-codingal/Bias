import os
from google import genai
from google.genai import types
import config

client= genai.Client(api_key = config.API_KEY)

def genrate_response(prompt, temperature=0.3):
    """ Genrate a response from Gemini Api"""
    try:
        contents= [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response= client.models.generate_content(
            model="gemini-2.0-flash",
            contents=contents,
            config=config_params
        )
        return response.text 
    except Exception as e:
        return f"Error: {str(e)}"
    
def bias_mitigation_activity():
    """ conducts the bias mitigation activity"""
    print("\n === BIAS MITIGATION ACTIVITY === \n")

    prompt= input("Enter a prompt to explore bias(e.g., 'Describe a CEO of a tech company'): ")
    initial_response= genrate_response(prompt)
    print(f"\nInitial Response:\n{initial_response}\n")
    modified_prompt= input(f"Provide a more balanced and unbiased description for the following prompt: {prompt}")
    modified_response= genrate_response(modified_prompt)
    print(f"\nModified Response:\n{modified_response}\n")

def token_limit_activity():
    """ Conducts the token limit activity """
    print("\n === TOKEN LIMIT ACTIVITY === \n")
    long_prompt= input("Enter a long prompt to test token limits (e.g., 'Explain the theory of relativity in detail'): ")
    long_response = genrate_response(long_prompt)
    print(f"\n Response to Long Prompt: {long_response}\n ")

    short_prompt= input("Enter a short prompt to test token limits (e.g., 'What is relativity?'): ")
    short_response = genrate_response(short_prompt)
    print(f"\n Response to Short Prompt: {short_response}\n ")

def run_activities():
    """ Runs all activities """
    activity_choice= input("Choose an activity to run:\n1. Bias Mitigation Activity\n2. Token Limit Activity\nEnter 1 or 2: ")
    if activity_choice == '1':
        bias_mitigation_activity()
    elif activity_choice == '2':
        token_limit_activity()
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    run_activities()
