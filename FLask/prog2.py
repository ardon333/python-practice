from flask import Flask

app=Flask(__name__)

@app.route("/")
def fun():
    return "<h1>This is the main page </h1>"



@app.route("/puppy/<name>")
def info(name):
    if not name.endswith("y"):
        name=name+"y"
    

    elif name.endswith("y"):
        name=name[:-1]+"iful"

    return f"<h1>This is the name of the puppy : {name}</h1>"


if __name__=="__main__":
    app.run(debug=True, port=5001)
