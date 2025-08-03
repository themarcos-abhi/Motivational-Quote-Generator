# Motivational Quote Generator using Generative AI

Welcome to the **Motivational Quote Generator**, a wellness-focused AI project that uses the power of **Generative AI** to deliver personalized encouragement based on how you're feeling.

Whether you're feeling sad, tired, anxious, or just need a little push — this tool will generate a **motivational quote or wellness suggestion** tailored specifically to your emotional state.

### ✨ What makes this project special?
-  Powered by **Gemini 2.0 Flash** for fast, context-aware text generation
-  Uses **few-shot prompting** to teach the model how to respond
-  Produces output in structured **JSON format**
-  Interactive design with dropdowns and text input
-  Built with a focus on **mental wellness, simplicity, and Gen AI capabilities**

> It's more than just quotes — it's personalized digital support, one message at a time 💬✨

Let's get inspired! 💡


## ⚙️ Technologies & Libraries Used

| Tool/Library      | Purpose                                                   |
|-------------------|-----------------------------------------------------------|
| `google.generativeai` | Access to Gemini API for text generation                  |
| `ipywidgets`      | Creating dropdowns, text boxes, and display UI            |
| `IPython.display` | Displaying styled output in Jupyter Notebook              |
| `kaggle_secrets`  | Securing the Gemini API Key inside Kaggle                 |
| `json`            | Structured response parsing                               |
| `datetime`        | Optional timestamp integration (future use)               |


## ✨ Generative AI Capabilities Demonstrated

| Capability               | How it's Implemented                                         |
|--------------------------|--------------------------------------------------------------|
| ✅ Controlled Generation | Emotion (e.g., sad, happy) passed in prompt to control quote type. |
| ✅ Few-shot Prompting    | Two sample quotes shown per emotion before generation.       |
| ✅ Structured Output     | Response forced to be JSON like: {"emotion": "...", "message": "..."} |


## 🧪 How it Works

1. User selects emotion or types how they feel
2. App sends a prompt with examples to Gemini
3. Gemini responds with a structured JSON quote
4. The quote is extracted and displayed in a styled format

The **controlled generation** is achieved by passing the user's emotion (like 'sad', 'happy', etc.) to the model, guiding the response. The model generates motivational content based on **few-shot examples** and returns the result in **JSON** format for structured parsing.


## 🖥️ Let's Get Started!

### ✨ Step 1: Import Libraries

The first step is to import the necessary libraries for the notebook. This includes tools for connecting to Gemini, widgets for user input, and displaying the results.


# Step 2: Configure the Google Generative AI (Gemini)

# Step 3: Emotion Dropdown Widget (for text input)

# ✨ Step 4: Simulated Audio Input (Text Box)

# ✨ Step 5: Few-shot Prompt Examples ✨

# ✨ Step 6: Weather Function (Simulated Function Calling)

# ✨ Step 7: Generate Quote or Suggestion

# ✨ Step 8: Use Audio Input (simulated) or Dropdown

# ✨ Step 9: Display Result

# ✨ Step 10: Save to File & Download

# Conclusion
This project demonstrates how to combine:

User interaction via widgets

Few-shot prompting and controlled generation for AI response

Structured JSON output to maintain clarity and usability

By leveraging Generative AI for personalized motivational content, this project serves as a practical example of how AI can be used for mental wellness.

Built with ❤️ using Gemini 2.0 Flash and Python.
