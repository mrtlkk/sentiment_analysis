import joblib
import gradio as gr

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

label_map = {
    0: "Negatif",
    1: "Pozitif",
    2: "Nötr"
}

def predict(text):
    text = text.lower()
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    proba = model.predict_proba(vec).max()
    return f"{label_map[pred]} ({proba:.2f})"

with gr.Blocks() as app:
    gr.Markdown("# Trendyol Yorum Duygu Analizi")

    with gr.Row():
        with gr.Column():
            text_input = gr.Textbox(
                lines=5,
                placeholder="Yorumu buraya yaz...",
                label="Yorum"
            )

        with gr.Column():
            output = gr.Textbox(
                label="Sonuç",
                interactive=False
            )

    btn = gr.Button("Analiz Et")

    btn.click(fn=predict, inputs=text_input, outputs=output)

if __name__ == "__main__":
    app.launch()