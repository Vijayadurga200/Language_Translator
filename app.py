from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    input_text = ""
    src_lang = ""
    dest_lang = ""

    if request.method == "POST":
        input_text = request.form.get("text")
        src_lang = request.form.get("src_lang")
        dest_lang = request.form.get("dest_lang")

        if input_text and src_lang and dest_lang:
            try:
                translated_text = GoogleTranslator(
                    source=src_lang,
                    target=dest_lang
                ).translate(input_text)
            except Exception as e:
                translated_text = "Translation Error!"

    return render_template(
        "index.html",
        translated_text=translated_text,
        input_text=input_text,
        src_lang=src_lang,
        dest_lang=dest_lang
    )

if __name__ == "__main__":
    app.run(debug=True)
