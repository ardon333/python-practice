from flask import Flask,render_template,request


app=Flask(__name__)

@app.route("/")
def main():
    return render_template("index.html")


@app.route("/signup_form")
def signup():
    return render_template("signup.html")


@app.route("/thankyou_last")
def thankyou():
    first=request.args.get('first')
    last=request.args.get('last')

    return render_template("thankyou_page.html",first=first,last=last)

if __name__=="__main__":
    app.run(debug=True,port=5001)