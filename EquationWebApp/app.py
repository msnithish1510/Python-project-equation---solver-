from flask import Flask, render_template, request
from sympy import symbols, Eq, solve, sympify, expand, simplify, factor, cancel, apart

app = Flask(__name__)
x = symbols('x')

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    expression = ""
    operation = ""

    if request.method == "POST":
        operation = request.form["operation"]
        expression = request.form["expression"]

        try:
            if operation == "linear":
                left, right = expression.split("=")
                equation = Eq(sympify(left), sympify(right))
                result = str(solve(equation, x))

            elif operation == "quadratic":
                left, right = expression.split("=")
                equation = Eq(sympify(left), sympify(right))
                result = str(solve(equation, x))

            elif operation == "expand":
                result = str(expand(sympify(expression)))

            elif operation == "simplify":
                expr = sympify(expression)
                result = str(cancel(factor(simplify(expr))))

        except:
            result = "Invalid Input! Check Example Format."

    return render_template("index.html",
                           result=result,
                           expression=expression,
                           operation=operation)

if __name__ == "__main__":
    app.run(debug=True)