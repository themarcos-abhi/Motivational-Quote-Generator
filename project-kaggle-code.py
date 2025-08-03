# ✨ Step 1: Import Libraries
from kaggle_secrets import UserSecretsClient
import google.generativeai as genai
import ipywidgets as widgets
from IPython.display import display, FileLink
from datetime import datetime
import json


# ✨ Step 2: Configure Gemini API
GOOGLE_API_KEY = UserSecretsClient().get_secret("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

# ✨ Step 3: Create Emotion Dropdown
emotion_dropdown = widgets.Dropdown(
    options=["general", "sad", "tired", "anxious", "happy"],
    value="general",
    description="Emotion:"
)
display(emotion_dropdown)

# Step 4: Simulated Audio Input (Text Box)
audio_input_box = widgets.Text(
    value='',
    placeholder='Type how you feel (simulating voice input)...',
    description='Audio Input:',
    layout=widgets.Layout(width='80%')
)
display(audio_input_box)

# ✨ Step 5: Few-shot Prompt Examples
few_shot_examples = {
    "sad": [
        "Tough times don’t last, but tough people do.",
        "Every storm runs out of rain."
    ],
    "tired": [
        "Rest if you must, but don’t quit.",
        "You’ve done enough for today. Recharge and try again tomorrow."
    ],
    "anxious": [
        "You are bigger than whatever is making you anxious.",
        "Inhale confidence, exhale doubt."
    ],
    "happy": [
        "Let your joy inspire someone else today.",
        "Happiness grows when you share it."
    ],
    "general": [
        "Believe you can and you're halfway there.",
        "Your potential is endless."
    ]
}


def get_weather():
    return "sunny"  # Replace with real API if needed

def generate_wellness(emotion="general", audio_input=None):
    if audio_input:
        emotion = audio_input.lower()
    examples = few_shot_examples.get(emotion, few_shot_examples["general"])
    examples_str = "\n".join([f"- {quote}" for quote in examples])
    
    prompt = (
        f"You are a wellness assistant. Here are some example motivational quotes for someone feeling {emotion}:\n"
    f"{examples_str}\n\n"
    f"Now, generate exactly one motivational quote or wellness suggestion for someone who feels {emotion}. "
    f"Respond ONLY in JSON format like this (no explanations):\n\n"
    f'{{"emotion": "{emotion}", "message": "your quote or wellness suggestion here"}}'
    )
    
    response = model.generate_content(prompt)

    try:
        cleaned_response = response.text.strip().strip("`")  # Remove backticks
        if cleaned_response.startswith("json"):
            cleaned_response = cleaned_response[4:].strip()  # Remove 'json' if it's there
        wellness_data = json.loads(cleaned_response)
        message = wellness_data["message"].strip()
    except Exception:
        # Fallback: extract the first line of Gemini’s response as quote
        message = response.text.strip().split("\n")[0].replace('"', '').strip()

    return message

user_emotion_input = audio_input_box.value.strip()
if user_emotion_input:
    quote = generate_wellness(audio_input=user_emotion_input)
else:
    quote = generate_wellness(emotion=emotion_dropdown.value)

# ✨ Display Output Nicely
output_box = widgets.Output()
with output_box:
    display(widgets.HTML(f"<h3>✨ Here's your wellness message! ✨</h3><p style='font-size: 18px;'>“{quote}”</p>"))

display(output_box)


filename = f"wellness_message_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write(quote)

display(FileLink(filename))
