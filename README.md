# Small Streamlit apps

Five small apps I built in 2024, when I was learning Streamlit. They had their own repos before. Now they live here together, with their old commits, and I repaired them.

<p align="center">
  <img src="docs/sketch.png" width="720" alt="A photo of Muhammad Ibrahim Qasmi and the same photo as a pencil sketch">
</p>

| App | What it does | You need |
|---|---|---|
| [bmi-calculator](bmi-calculator/app.py) | Your Body Mass Index from weight and height | nothing |
| [pencil-sketch](pencil-sketch/app.py) | Turns a photo into a pencil drawing | nothing |
| [to-do-list](to-do-list/app.py) | Tasks with a date and a category, saved in SQLite | nothing |
| [audio-sentiment](audio-sentiment/app.py) | Writes down what you say, and tells you if it sounds positive or negative | internet |
| [chat-with-pdf](chat-with-pdf/app.py) | Answers questions about your PDFs, and shows the page | your own [Cohere API key](#the-key-for-chat-with-pdf) |

## Run one

Each folder has one `app.py` and its own `requirements.txt`. For example:

```bash
git clone https://github.com/muhammadibrahim313/small-streamlit-apps.git
cd small-streamlit-apps/pencil-sketch
pip install -r requirements.txt
streamlit run app.py
```

### The key for chat-with-pdf

This app does not work without your own Cohere API key. There is no key in this repo.

1. Make a key at [dashboard.cohere.com/api-keys](https://dashboard.cohere.com/api-keys).
2. Start the app and paste the key in the field on the left. Or set it before you start:

```bash
export COHERE_API_KEY="your-key"
streamlit run app.py
```

I updated this app without a Cohere key, so its answers are not tested with the real service yet. If the model name no longer works, set another one with `COHERE_MODEL`.

## What you can learn from each

- **bmi-calculator:** inputs, columns and a download button
- **pencil-sketch:** pictures with OpenCV. The trick is to divide the grey photo by a blurred copy of itself
- **to-do-list:** keep data in a database, and react to a click
- **audio-sentiment:** speech to text, then a ready model from Hugging Face. The model loads only once
- **chat-with-pdf:** search in your own files with LlamaIndex (RAG). The files are read only once

## Good to know

- `audio-sentiment` sends your recording to Google's speech service. `chat-with-pdf` sends the text of your PDFs to Cohere.
- `audio-sentiment` downloads a model the first time you use it.

## Author

Muhammad Ibrahim Qasmi · [Website](https://ibrahimqasmi.com) · [Kaggle](https://kaggle.ibrahimqasmi.com/ibrahimqasimi) · [LinkedIn](https://www.linkedin.com/in/ibrahimqasmi313/)
