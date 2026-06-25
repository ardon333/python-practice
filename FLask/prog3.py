from flask import Flask,render_template

app=Flask(__name__)

@app.route("/")
def info():
    myname="ardon"
    letters=list(myname)
    plane_dict={
        "model":"airbus"
    }

    #tempalte variable to send something to html and jinj2 replaces this in the html file
    return render_template("basic.html",name=myname,letters1=letters,dict1=plane_dict)


if __name__=="__main__":
    app.run(debug=True)
