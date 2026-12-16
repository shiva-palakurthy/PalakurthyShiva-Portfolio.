# Import LangChain's Gemini chat-model wrapper
from langchain_google_genai import ChatGoogleGenerativeAI
# Import the helper that loads variables from a .env file
from dotenv import load_dotenv
# Import Python's os module; it is not actually used in this script
import os


load_dotenv()# Load environment variables, such as GOOGLE_API_KEY, from .env
# Create the Gemini chat-model object
llm = ChatGoogleGenerativeAI(           
    #model="gemini-3.1-flash-lite"
    model="gemini-3.1-flash-lite"
    ,
)

response = llm.invoke("what is the capital of france?") # Send the question and get the model response
#response = llm.invoke("My daddy give me 10 balls and given 5 balls to my sister and my sister give 2 balls to his friend and my take all the balls from my sister and me and give half to my mom and he give the remaining to us equal how many balls did i have now?")
print(response)
#print(response.content)

print("\n Complete Response:")
print(response)# Print the complete response object

print("\nOnly AI Answer:")
print(response.content)# Commented-out option to print only the answer text# Print only the AI-generated answer text

print("\nResponse Type:")
print(type(response)) # Show the Python type of the response object

print("\nToken Usage:")
print(response.usage_metadata) # Print token-usage metadata if the response provides it