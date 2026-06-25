from flask import Flask,render_template

app=Flask(__name__)

@app.route("/")
def info():
    myname="Ardon"
    return render_template("/inheritance/about.html",name=myname)

@app.route("/check/<name>")
def fun(name):
    return render_template("/inheritance/printname.html",buddy=name,name="Ardon")

if __name__=="__main__":
    app.run(debug=True)
