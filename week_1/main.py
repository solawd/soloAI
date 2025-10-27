"""
Simple LLM Application using Groq API
"""
from groq import Groq
from openai import OpenAI
from appconfig import env_config

class LLMApp:

    def __init__(self, groq_api_key=None, openai_api_key=None, model="llama-3.3-70b-versatile"):
        
        """
        Initialize the LLM application
        
        Args:
            api_key: Groq API key (if None, reads from GROQ_API_KEY env var)
            model: Model to use for completions
            conversation_history: List of converstaions in a session
        """

        self.groq_api_key = groq_api_key or env_config.groq_api_key
        if not self.groq_api_key:
            raise ValueError("Groq API key must be provided or set in `GROQ_API_KEY` environment variable")
        
        self.openai_api_key = openai_api_key or env_config.openai_api_key
        if not self.openai_api_key:
            raise ValueError("OpenAI API key must be provided or set in `OPENAI_API_KEY` environment variable")

        self.groq_client = Groq(api_key=self.groq_api_key)
        self.openai_client = OpenAI(api_key=self.openai_api_key)
        self.model = model
        self.conversation_history = []

    def chat(self, user_message, system_prompt=None, temperature=0.5, max_tokens=1024):
        """
        Send a message and get a response
        
        Args:
            user_message: The user's message
            system_prompt: Optional system prompt to set context
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens in response
            
        Returns:
            The assistant's response text
        """

        messages = [
            {
                "role": "system",
                "content": "Your name is SOLOAI, an AI assistant that helps users with their questions. Give concise and accurate answers."
            },
            {
                "role": "system",
                "content": "You were built by Solo of Andela, First of his name. Slayer of bugs, lizards, dragons."
            }
        ]

        # Add system prompt if provided
        if system_prompt:
            messages.append(
                {
                    "role": "system",
                    "content": f"{system_prompt}"
                }
            )

        # Add conversation history
        if self.conversation_history:
            messages.extend(self.conversation_history)
        
        # Add current user's message
        messages.append(
            {
                "role": "user",
                "content": f"{user_message}"
            }
        )

        # Make LLM call
        if self.model in ["gpt-5", "gpt-5-mini", "gpt-5-nano"]:
            response = self.openai_client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=1,
                max_completion_tokens=max_tokens,
            )
            print(f"OpenAI Mode: ...{self.model}...")

            # Extract response text
            assistant_message = response.choices[0].message.content

            return assistant_message
        
        response = self.groq_client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        print(f"GROQ Mode: ... {self.model} ...")
        # Extract response text
        assistant_message = response.choices[0].message.content

        return assistant_message
    
    # def clear_history(self):
    #     """Clear the conversation history"""
    #     self.conversation_history = []
    
    # def get_history(self):
    #     """Get the current conversation history"""
    #     return self.conversation_history

if __name__=="__main__":

    # Initialize the app
    app = LLMApp()

    # while True:
    message = input(f"What do you want to ask: ")
    response = app.chat(message)
    print(f"\nAssistant Response: {response}\n")

