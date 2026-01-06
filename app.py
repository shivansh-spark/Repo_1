from flask import Flask, request, render_template_string
import re

app = Flask(__name__)

# ---------------- Multiplication Table HTML ----------------
table_html = """
<h2>Multiplication Table</h2>
<a href="/">Table</a> | <a href="/calculator">Calculator</a>

<form method="post">
    <input type="number" name="number" required>
    <button type="submit">Generate</button>
</form>

{% if table %}
<h3>Table of {{ number }}</h3>
<ul>
{% for row in table %}
    <li>{{ row }}</li>
{% endfor %}
</ul>
{% endif %}
"""

# ---------------- Calculator HTML ----------------
calc_html = """
<h2>Expression Calculator</h2>
<a href="/">Table</a> | <a href="/calculator">Calculator</a>

<form method="post">
    <input type="text" name="expression" placeholder="Example: 2+3-5+6" required>
    <button type="submit">Calculate</button>
</form>

{% if result is not none %}
<h3>Result: {{ result }}</h3>
{% endif %}

{% if error %}
<p style="color:red">{{ error }}</p>
{% endif %}
"""

# ---------------- Route: Multiplication Table ----------------
@app.route("/", methods=["GET", "POST"])
def table():
    table = []
    number = None

    if request.method == "POST":
        number = int(request.form["number"])
        table = [f"{number} x {i} = {number * i}" for i in range(1, 11)]

    return render_template_string(table_html, table=table, number=number)

# ---------------- Route: Calculator ----------------
@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    result = None
    error = None

    if request.method == "POST":
        expression = request.form["expression"]

        # allow only safe characters
        if re.fullmatch(r"[0-9+\-*/(). ]+", expression):
            try:
                result = eval(expression)
            except:
                error = "Invalid expression"
        else:
            error = "Only numbers and + - * / allowed"

    return render_template_string(calc_html, result=result, error=error)

# ---------------- Run the App ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
