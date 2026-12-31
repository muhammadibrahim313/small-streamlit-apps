# Small Streamlit apps

Five small apps I built in 2024, when I was learning Streamlit. They had their own repos before. Now they live here together, with their old commits, and I repaired them so they run again.

<p align="center">
  <img src="docs/sketch.png" width="720" alt="A photo of Muhammad Ibrahim Qasmi and the same photo as a pencil sketch">
</p>

| App | What it does | You need |
|---|---|---|
| [bmi-calculator](bmi-calculator/app.py) | Your Body Mass Index from weight and height | nothing |
| [pencil-sketch](pencil-sketch/app.py) | Turns a photo into a pencil drawing | nothing |
| [to-do-list](to-do-list/app.py) | Tasks with a date and a category, saved in SQLite | nothing |
| [audio-sentiment](audio-sentiment/app.py) | Writes down what you say, and tells you if it sounds positive or negative | internet |
| [chat-with-pdf](chat-with-pdf/app.py) | Answers questions about your PDFs, and shows the page | a [Cohere](https://dashboard.cohere.com/api-keys) key |

## Run one

Each folder has one `app.py` and its own `requirements.txt`. For example:

```bash
git clone https://github.com/muhammadibrahim313/small-streamlit-apps.git
cd small-streamlit-apps/pencil-sketch
pip install -r requirements.txt
streamlit run app.py
```

## What you can learn from each

- **bmi-calculator:** inputs, columns and a download button
- **pencil-sketch:** pictures with OpenCV. The trick is to divide the grey photo by a blurred copy of itself
- **to-do-list:** keep data in a database, and react to a click
- **audio-sentiment:** speech to text, then a ready model from Hugging Face. The model loads only once
- **chat-with-pdf:** search in your own files with LlamaIndex (RAG). The files are read only once

## Good to know

- `audio-sentiment` sends your recording to Google's speech service. `chat-with-pdf` sends the text of your PDFs to Cohere.
- `audio-sentiment` downloads a model the first time you use it.
- If Cohere retires the model, set another one with the variable `COHERE_MODEL`.

## Author

Muhammad Ibrahim Qasmi · [Website](https://ibrahimqasmi.com) · [Kaggle](https://kaggle.ibrahimqasmi.com/ibrahimqasimi) · [LinkedIn](https://www.linkedin.com/in/ibrahimqasmi313/)
