from flask import Flask,render_template

app=Flask(__name__)


@app.route("/")
def info():

    list1=[1,2,3,4,5]
    return render_template("control.html",mylist=list1)



if __name__=="__main__":
    app.run(debug=True)