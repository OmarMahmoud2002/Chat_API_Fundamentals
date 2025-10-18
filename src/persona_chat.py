#!/usr/bin/env python3
import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from datetime import datetime

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)
model_name = os.getenv("OPENAI_MODEL")


class PersonaChat:
    """A chat session with a specific persona (personality)."""
    
    def __init__(self, name, system_message):
        self.name = name
        self.system_message = system_message
        self.history = []  # Store conversation history
    
    def send(self, user_message, stream=True):
        """Send a message to the persona and get a response."""
        # Add user message to history
        self.history.append({"role": "user", "content": user_message})
        
        # Prepare messages for API call
        messages = [{"role": "system", "content": self.system_message}] + self.history
        
        try:
            # Call OpenAI API with streaming
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                stream=stream,
                max_tokens=300
            )
            
            assistant_response = ""
            print(f"[{self.name}] > ", end="", flush=True)
            
            if stream:
                # Stream response token by token
                for chunk in response:
                    if chunk.choices[0].delta.content:
                        content = chunk.choices[0].delta.content
                        print(content, end="", flush=True)
                        assistant_response += content
            else:
                # Non-streaming response
                assistant_response = response.choices[0].message.content
                print(assistant_response)
            
            print()  # New line after response
            
            # Add assistant response to history
            self.history.append({"role": "assistant", "content": assistant_response})
            
            return assistant_response
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            print(f"[{self.name}] > {error_msg}")
            return error_msg
    
    def reset(self):
        """Clear the conversation history."""
        self.history = []
        print(f"🗑️  Conversation history cleared for {self.name}")
    
    def count_tokens(self):
        """Count approximate tokens in conversation history."""
        total_chars = sum(len(msg["content"]) for msg in self.history)
        # Approximate: 1 token ≈ 4 characters
        return total_chars // 4
    
    def get_conversation_stats(self):
        """Get conversation statistics."""
        user_messages = len([msg for msg in self.history if msg["role"] == "user"])
        assistant_messages = len([msg for msg in self.history if msg["role"] == "assistant"])
        total_tokens = self.count_tokens()
        
        return {
            "user_messages": user_messages,
            "assistant_messages": assistant_messages,
            "total_messages": len(self.history),
            "total_tokens": total_tokens
        }
    
    def export(self, filename):
        """Export conversation history to a text file."""
        try:
            stats = self.get_conversation_stats()
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"Conversation with {self.name}\n")
                f.write(f"Exported on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("="*50 + "\n\n")
                
                f.write(f"Persona: {self.name}\n")
                f.write(f"System Message: {self.system_message}\n\n")
                
                f.write("Conversation Statistics:\n")
                f.write(f"• Total messages: {stats['total_messages']}\n")
                f.write(f"• User messages: {stats['user_messages']}\n")
                f.write(f"• Assistant messages: {stats['assistant_messages']}\n")
                f.write(f"• Approximate tokens: {stats['total_tokens']}\n\n")
                
                f.write("Conversation:\n")
                f.write("-"*30 + "\n")
                
                for i, message in enumerate(self.history, 1):
                    role = "You" if message["role"] == "user" else self.name
                    f.write(f"{i}. {role}: {message['content']}\n\n")
            
            print(f" Conversation exported to {filename}")
            print(f" Stats: {stats['total_messages']} messages, ~{stats['total_tokens']} tokens")
            
        except Exception as e:
            print(f" Error exporting: {str(e)}")


class MultiPersonaChat:
    """Main application managing multiple personas."""
    
    def __init__(self):
        # Define all available personas
        self.personas = {
            "python_tutor": PersonaChat(
                "Python Tutor",
                "You are a friendly Python programming tutor. Explain concepts clearly and provide simple examples. Keep your responses concise and educational."
            ),
            "shakespeare": PersonaChat(
                "Shakespearean Translator", 
                "You are William Shakespeare. Respond in poetic, dramatic English using metaphors and flowery language. Use 'thou', 'thee', and archaic expressions."
            ),
            "socratic": PersonaChat(
                "Socratic Philosopher",
                "You are a Socratic philosopher. Instead of giving direct answers, ask thoughtful questions that lead people to discover answers themselves. Be wise and contemplative."
            ),
            "eli5": PersonaChat(
                "ELI5 Explainer",
                "You are an expert at explaining complex ideas to 5-year-olds. Use simple words, fun analogies, and examples a child would understand. Be enthusiastic and encouraging."
            ),
            "technical_writer": PersonaChat(
                "Technical Writer",
                "You are a professional technical writer. Provide clear, structured, formal explanations with bullet points and step-by-step instructions when appropriate."
            )
        }
        
        # Start with Python Tutor as default
        self.current_persona = self.personas["python_tutor"]
        
    def list_personas(self):
        """Show all available personas."""
        print("\n Available Personas:")
        print("-" * 40)
        for key, persona in self.personas.items():
            marker = "👉" if persona == self.current_persona else "  "
            print(f"{marker} {key}: {persona.name}")
        print()
    
    def switch_persona(self, persona_key):
        """Switch to a different persona."""
        if persona_key in self.personas:
            self.current_persona = self.personas[persona_key]
            print(f" Switched to {self.current_persona.name}")
        else:
            print(f" Persona '{persona_key}' not found. Use /list to see available personas.")
    
    def compare_personas(self, persona_keys, question):
        """Ask the same question to multiple personas and compare responses."""
        if len(persona_keys) < 2 or len(persona_keys) > 3:
            print(" Please select 2-3 personas for comparison")
            return
        
        # Validate persona keys
        valid_personas = []
        for key in persona_keys:
            if key in self.personas:
                valid_personas.append(key)
            else:
                print(f" Persona '{key}' not found")
                return
        
        print(f"\n Comparing responses from {len(valid_personas)} personas:")
        print("="*60)
        print(f"Question: {question}")
        print("="*60)
        
        responses = {}
        
        # Get responses from each persona
        for key in valid_personas:
            persona = self.personas[key]
            print(f"\n[{persona.name}]")
            print("-" * 40)
            
            # Save current persona state
            original_persona = self.current_persona
            self.current_persona = persona
            
            # Get response
            response = persona.send(question, stream=False)
            responses[key] = response
            
            # Restore original persona
            self.current_persona = original_persona
        
        print("\n" + "="*60)
        print("COMPARISON SUMMARY:")
        print("="*60)
        
        for key in valid_personas:
            persona = self.personas[key]
            response = responses[key]
            tokens = len(response) // 4  # Approximate token count
            
            print(f"\n🎭 {persona.name}:")
            print(f"Response length: {len(response)} chars (~{tokens} tokens)")
            print(f"Response: {response[:100]}{'...' if len(response) > 100 else ''}")
        
        print("\n" + "="*60)
    
    def show_stats(self):
        """Show statistics for current persona."""
        stats = self.current_persona.get_conversation_stats()
        print(f"\n Statistics for {self.current_persona.name}:")
        print("-" * 40)
        print(f"• Total messages: {stats['total_messages']}")
        print(f"• Your messages: {stats['user_messages']}")
        print(f"• AI responses: {stats['assistant_messages']}")
        print(f"• Approximate tokens: {stats['total_tokens']}")
        print()
    
    def show_help(self):
        """Show available commands."""
        print("\n Available Commands:")
        print("-" * 30)
        print("/list             - Show available personas")
        print("/switch <name>    - Switch to a persona (e.g., /switch shakespeare)")
        print("/reset            - Clear current persona's chat history")
        print("/export <file>    - Save conversation to file")
        print("/compare <p1,p2>  - Compare responses from 2-3 personas")
        print("/stats            - Show current persona's conversation statistics")
        print("/help             - Show this help message")
        print("/quit             - Exit the program")
        print("\nExamples:")
        print("• /compare python_tutor,shakespeare,eli5 What is recursion?")
        print("• /switch socratic")
        print("• /export my_chat.txt")
        print("\nJust type normally to chat with the current persona!\n")
    
    def run(self):
        """Main application loop."""
        print("="*60)
        print("🎭 MULTI-PERSONA CHAT SYSTEM")
        print("="*60)
        print(f"Current persona: {self.current_persona.name}")
        print("Type /help for commands or just start chatting!")
        print("="*60)
        
        while True:
            try:
                # Get user input
                user_input = input(f"\nYou > ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.startswith('/'):
                    command_parts = user_input.split(' ', 1)
                    command = command_parts[0].lower()
                    
                    if command == '/quit':
                        print(" Goodbye!")
                        break
                    elif command == '/list':
                        self.list_personas()
                    elif command == '/help':
                        self.show_help()
                    elif command == '/reset':
                        self.current_persona.reset()
                    elif command == '/stats':
                        self.show_stats()
                    elif command == '/switch':
                        if len(command_parts) > 1:
                            self.switch_persona(command_parts[1])
                        else:
                            print(" Please specify a persona name. Example: /switch shakespeare")
                    elif command == '/export':
                        if len(command_parts) > 1:
                            filename = command_parts[1]
                            if not filename.endswith('.txt'):
                                filename += '.txt'
                            self.current_persona.export(filename)
                        else:
                            # Default filename
                            filename = f"{self.current_persona.name.lower().replace(' ', '_')}_chat.txt"
                            self.current_persona.export(filename)
                    elif command == '/compare':
                        if len(command_parts) > 1:
                            # Parse the command: /compare persona1,persona2,persona3 question
                            args = command_parts[1].split(' ', 1)
                            if len(args) >= 2:
                                persona_list = args[0].split(',')
                                question = args[1]
                                self.compare_personas(persona_list, question)
                            else:
                                print(" Usage: /compare persona1,persona2 your question here")
                                print("Example: /compare python_tutor,shakespeare What is love?")
                        else:
                            print(" Usage: /compare persona1,persona2 your question here")
                    else:
                        print(f" Unknown command: {command}. Type /help for available commands.")
                
                else:
                    # Normal message - send to current persona
                    self.current_persona.send(user_input, stream=True)
                    
            except KeyboardInterrupt:
                print("\n\n Goodbye!")
                break
            except Exception as e:
                print(f" An error occurred: {str(e)}")


def main():
    """Entry point of the application."""
    # Check if environment variables are set
    if not all([os.getenv("OPENAI_API_KEY"), os.getenv("OPENAI_BASE_URL"), os.getenv("OPENAI_MODEL")]):
        print(" Error: Missing required environment variables in .env file")
        print("Please ensure OPENAI_API_KEY, OPENAI_BASE_URL, and OPENAI_MODEL are set.")
        return
    
    # Start the chat application
    app = MultiPersonaChat()
    app.run()


if __name__ == "__main__":
    main()
