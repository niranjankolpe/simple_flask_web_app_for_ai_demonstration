from flask import Flask, request, render_template_string
import requests, json
import os

AI_MODEL_NAME = os.environ['AI_MODEL_NAME']
URL = os.environ['URL']

app = Flask(__name__)

HTML = """
<!doctype html>
<title>GPT Chat</title>
<h2>Ask {{AI_MODEL_NAME}}</h2>
<form method="post">
  <input name="prompt" style="width:300px">
  <input type="submit" value="Ask">
</form>
{% if response %}
  <h3>Response:</h3>
  <p>{{ response }}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def index():
    response_text = None
    if request.method == "POST":
        prompt = request.form["prompt"]
        payload = {"model": AI_MODEL_NAME, "prompt": prompt}
        r = requests.post(URL, json=payload, stream=True)

        chunks = []
        for line in r.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                chunks.append(data.get("response", ""))

        response_text = "".join(chunks)

    return render_template_string(HTML, response=response_text, AI_MODEL_NAME=AI_MODEL_NAME)

if __name__ == "__main__":
    app.run(debug=True)
