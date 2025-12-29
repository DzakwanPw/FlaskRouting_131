from flask import Flask, render_template, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    name = ""
    show_result = False
    
    if request.method == "POST":
        name_input = request.form.get("name", "").strip()
        if name_input:
            name = escape(name_input)
            show_result = True
    
    return render_template("index.html", name=name, show_result=show_result)

if __name__ == "__main__":
    app.run(debug=True)