from flask import Flask


app = Flask(__name__)

@app.route("/")               ## static route
def home():
    return "Hello Flask!, home page"

@app.route("/users")          ## static route
def users():
    return "Welcome to user page"

@app.route("/users/<name>")   ## Dynamic route
def user(name):
    return f"Hello {name}"


@app.route("/students/<name>/<course>")   
def students(name,course):
    return f"Hii, I am {name} and I am leaning {course}"

if __name__== "__main__":
    app.run(debug=True)


