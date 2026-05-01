from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/build", methods=["GET", "POST"])
def build():
    result = None

    if request.method == "POST":
        website_name = request.form.get("name")
        website_type = request.form.get("type")

        # simulasi IP server
        import random
        ip = f"192.168.{random.randint(0,255)}.{random.randint(0,255)}"

        result = {
            "name": website_name,
            "type": website_type,
            "ip": ip,
            "status": "SUCCESS BUILD ✅"
        }

    return render_template("build.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
    import os

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
