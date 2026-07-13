from flask import Flask, render_template, request, redirect

app = Flask(__name__)

donors = []

@app.route("/")
def home():
    return render_template("index.html", donors=donors)

@app.route("/add", methods=["POST"])
def add():
    donor = {
        "name": request.form["name"],
        "age": request.form["age"],
        "blood": request.form["blood"],
        "phone": request.form["phone"],
        "city": request.form["city"]
    }
    donors.append(donor)
    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    if id < len(donors):
        donors.pop(id)
    return redirect("/")

@app.route("/search", methods=["POST"])
def search():
    blood = request.form["blood"]
    result = [d for d in donors if d["blood"] == blood]
    return render_template("index.html", donors=result)

if __name__ == "__main__":
    app.run(debug=True)