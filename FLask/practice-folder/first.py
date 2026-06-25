from flask import Flask, render_template

app=Flask(__name__)

@app.route("/")
def info():
    return "<h1>Hello world this is a sample program</h1>"

@app.route("/sample")
def info2():
    return "<h1>This is a sample page, forwarded</h1>"

@app.route("/person/<person>")
def find(person):
    a=person.upper()
    
    return f"<h1>You searched for : {a}</h1>"

@app.route("/base")
def landingpage():

    name="python flask"
    subjects=["cs","it","ds","aiml"]
    return render_template("base.html", language=name, subject=subjects)


@app.route("/next")
def nextpage():

    return render_template("next.html")


@app.route("/display")
def displaypage():

    firstname="ardon"
    lastname="kotey"
    return render_template("display.html",fname=firstname,lname=lastname)

if __name__=="__main__":
    app.run(debug=True)