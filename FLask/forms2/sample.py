from flask import Flask, render_template,request
import re

app=Flask(__name__)


@app.route("/")
def home():
    return render_template("base.html")


@app.route("/input_username")
def username():
    return render_template("username.html")


@app.route("/check_username")
def check():
    username=request.args.get('username')
    regular1="[a-z]"
    regular2="[A-Z]"
    regular3="[0-9]"

    
    value=False

    if re.findall(regular1,username) and re.findall(regular2,username) and (re.search(regular3,username)):
        value=True


    return render_template("check.html",answer=value)



if __name__=="__main__":
    app.run(debug=True,port=5001)