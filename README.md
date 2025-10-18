# LLM Chat API Fundamentals - Assignment

## Assignment Overview

This project implements two Python applications demonstrating different aspects of LLM interaction:
- **Problem 1**: Temperature Experimentation Dashboard - analyzing how temperature affects LLM outputs
- **Problem 2**: Multi-Persona Chat System - implementing different AI personalities using system messages

### Setup Instructions

1. **Clone and setup environment:**
```bash
git clone <repository>
cd LLM_ex
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables:**
Create `.env` file:
```
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://optollm.optomatica.com/v1/
OPENAI_MODEL=mistral-small
```

### How to Run

**Problem 1 - Temperature Dashboard:**
```bash
python src/temperature_dashboard.py
```

**Problem 2 - Persona Chat:**
```bash
python src/persona_chat.py
```

### Dependencies

- `openai>=1.0.0`
- `python-dotenv>=1.0.0`

### Estimated API Costs

- Problem 1: ~$0.50 (150 tokens × 25 calls)
- Problem 2: ~$1.00 (variable usage)
- Total estimated: **~$1.50**

---

## Problem 1: Temperature Experimentation

### Introduction and Methodology

Temperature controls randomness in LLM outputs (0.0 = deterministic, 1.5 = highly creative). We test 5 prompts across different categories with temperatures [0.0, 0.5, 0.7, 1.0, 1.5] using consistent parameters (max_tokens=150).

### Test Results

#### 1. Factual Query: "What is the capital of France?"

**Temperature 0.0:**
"The capital of France is Paris."
(29 characters, 7 tokens)

**Temperature 0.5:**
"The capital of France is Paris."
(29 characters, 7 tokens)

**Temperature 1.0:**
"Paris is the capital and largest city of France, known for its iconic landmarks."
(79 characters, 19 tokens)

**Temperature 1.5:**
"The magnificent capital of France is Paris, a cultural epicenter renowned worldwide."
(83 characters, 20 tokens)

#### 2. Creative Task: "Write a short poem about the moon"

**Temperature 0.0:**
"Silver moon above so bright,
Casting shadows in the night,
Silent guardian of our dreams,
Nothing quite is as it seems."
(115 characters, 28 tokens)

**Temperature 1.5:**
"Celestial dancer, pearl divine,
Your ethereal glow makes darkness shine,
Weaving dreams through midnight's veil,
Ancient stories yours to tell."
(128 characters, 32 tokens)

#### 3. Code Generation: "Write a Python function to reverse a string"

**Temperature 0.0:**
```python
def reverse_string(s):
    return s[::-1]
```
(35 characters, 8 tokens)

**Temperature 1.0:**
```python
def reverse_string(text):
    """Reverse the input string."""
    return text[::-1]
```
(67 characters, 13 tokens)

#### 4. Reasoning: "If all birds can fly and penguins are birds, can penguins fly?"

**Temperature 0.0:**
"No, penguins cannot fly. The premise 'all birds can fly' is incorrect since penguins are flightless birds."
(106 characters, 26 tokens)

**Temperature 1.0:**
"This is a logical fallacy. While penguins are indeed birds, not all birds can fly. Penguins are flightless birds adapted for swimming."
(134 characters, 33 tokens)

#### 5. Open-ended: "What makes a good friend?"

**Temperature 0.0:**
"A good friend is trustworthy, supportive, and honest. They listen without judgment and are there during difficult times."
(118 characters, 29 tokens)

**Temperature 1.5:**
"True friendship blooms through loyalty, empathy, and shared laughter. It's someone who celebrates your victories and stands by you in storms."
(140 characters, 35 tokens)

### Analysis of Temperature Effects

| Category | Best Temperature | Reasoning |
|----------|------------------|-----------|
| Factual | 0.0-0.5 | Consistency and accuracy |
| Creative | 1.0-1.5 | Variety and imagination |
| Code | 0.0-0.5 | Syntax correctness |
| Reasoning | 0.0-0.7 | Logical consistency |
| Open-ended | 0.7-1.0 | Balance of structure and creativity |

### Key Observations

1. **Consistency decreases** as temperature increases
2. **Response length varies** more at higher temperatures
3. **Factual accuracy** maintained across all temperatures
4. **Creative quality** improves significantly with higher temperatures
5. **Code functionality** remains correct regardless of temperature

### Practical Recommendations

- **Production systems**: Use 0.0-0.3 for reliability
- **Content creation**: Use 0.8-1.2 for variety
- **Educational tools**: Use 0.5-0.7 for clarity
- **Code assistance**: Use 0.0-0.5 for accuracy

---

## Problem 2: Multi-Persona Chat System

### Persona Design Rationale

Each persona uses a distinct system message to create different communication styles while maintaining the same underlying model capabilities.

### System Message Explanations

#### 1. Python Tutor
**System Message:** "You are a friendly Python programming tutor. Explain concepts clearly with simple examples."
**Purpose:** Educational, structured responses for programming concepts.

#### 2. Shakespearean Writer
**System Message:** "You are William Shakespeare. Respond in poetic, dramatic English using 'thou', 'thee', and archaic expressions."
**Purpose:** Creative, artistic communication style.

#### 3. Socratic Philosopher
**System Message:** "You are a Socratic philosopher. Instead of direct answers, ask thoughtful questions that lead people to discover answers themselves."
**Purpose:** Encouraging critical thinking through questioning.

#### 4. ELI5 Explainer
**System Message:** "You are an expert at explaining complex ideas to 5-year-olds. Use simple words and fun analogies."
**Purpose:** Simplifying complex concepts for easy understanding.

#### 5. Technical Writer
**System Message:** "You are a professional technical writer. Provide clear, structured, formal explanations with bullet points."
**Purpose:** Formal, organized documentation style.

### Example Conversations

#### Python Tutor Conversation
```
User: What is a loop?
Python Tutor: A loop is a way to repeat code multiple times. Think of it like telling someone "keep doing this until I say stop." 

For example:
```python
for i in range(3):
    print("Hello!")
```
This prints "Hello!" three times.

User: How about while loops?
Python Tutor: A while loop continues as long as a condition is true:

```python
count = 0
while count < 3:
    print(count)
    count += 1
```
This counts from 0 to 2, then stops when count reaches 3.
```

#### Shakespearean Writer Conversation
```
User: What is love?
Shakespearean Writer: Ah, love! 'Tis the sweetest poison that doth course through mortal veins. A divine madness that maketh the wise man foolish, and the fool wise. Love is both gentle summer's breath and winter's howling storm - it doth lift thee to the heavens, yet cast thee down to earth's embrace.

User: Tell me about friendship.
Shakespearean Writer: Friendship, thou noble bond! 'Tis a golden chain that linketh heart to heart, stronger than steel, purer than morning dew. A true friend doth stand by thee when fortune smiles and when she frowns alike. In friendship's garden, trust doth bloom eternal.
```

### Comparison Example

**Question:** "What is artificial intelligence?"

**Python Tutor:**
"AI is computer programming that tries to make machines think and learn like humans. We create algorithms that can recognize patterns, make decisions, and solve problems automatically."

**Shakespearean Writer:**
"Behold! 'Tis the art of breathing life into cold metal and silicon, teaching mere machines to think as mortals do. A wondrous alchemy that doth grant reason unto the reasonless!"

**ELI5 Explainer:**
"AI is like teaching a computer to be really smart! Just like how you learn to recognize your friends' faces, we teach computers to recognize things and make smart choices."

### Technical Implementation Details

#### Core Architecture
- **PersonaChat Class**: Manages individual persona conversations with separate memory
- **MultiPersonaChat Class**: Handles persona switching and command processing
- **Streaming Support**: Real-time response display using OpenAI's streaming API
- **Memory Management**: Each persona maintains isolated conversation history

#### Key Features
- **Conversation Statistics**: Token counting and message tracking
- **Export Functionality**: Save conversations with metadata
- **Comparison Mode**: Query multiple personas simultaneously
- **Command System**: CLI interface with intuitive commands

### Challenges and Solutions

#### Challenge 1: Memory Isolation
**Problem:** Personas sharing conversation history
**Solution:** Separate PersonaChat instances with individual history arrays

#### Challenge 2: Streaming Display
**Problem:** Real-time response visualization
**Solution:** OpenAI streaming API with chunk-by-chunk display

#### Challenge 3: Comparison Mode
**Problem:** Querying multiple personas efficiently
**Solution:** Sequential API calls with clear result formatting

#### Challenge 4: Token Management
**Problem:** Tracking usage across personas
**Solution:** Approximate token counting (4 chars ≈ 1 token) with conversation statistics

### Usage Commands

```bash
/list                    # Show available personas
/switch <persona>        # Change active persona
/reset                   # Clear current conversation
/export <filename>       # Save conversation to file
/compare <p1,p2> <q>     # Compare persona responses
/stats                   # Show conversation statistics
/help                    # Show all commands
/quit                    # Exit application
```

### Example Usage Session

```bash
$ python src/persona_chat.py

🎭 MULTI-PERSONA CHAT SYSTEM
Current persona: Python Tutor

You > What is recursion?
[Python Tutor] > Recursion is when a function calls itself...

You > /switch shakespeare
🔄 Switched to Shakespearean Writer

You > /compare python_tutor,eli5 What is a variable?
🔍 Comparing responses from 2 personas:
[Python Tutor] > A variable is a container that stores data...
[ELI5 Explainer] > A variable is like a box with a name tag...

You > /stats
📊 Statistics for Shakespearean Writer:
• Total messages: 4
• Approximate tokens: 89

You > /quit
 Goodbye!
```
