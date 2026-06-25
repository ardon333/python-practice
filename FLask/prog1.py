"""
When you run a Flask app, your computer becomes a tiny web server:

It waits for a browser request (like visiting a URL)

It runs a Python function

It returns a response (HTML/text/JSON) back to the browser


"""


from flask import Flask
app=Flask(__name__)


#this is basically / - run on home page 
@app.route("/") #127.0.0.1:5000
def index():
    return "<h1>Hello World this is a flask application</h1>"


@app.route("/information")
def info():  #127.0.0.1:5000/information
    return "<h1>This is written in python and routed on a different page</h1>"


#dynamic routing
@app.route("/person/<name>")
def dynamic1(name):
    return "<h1> This is a page for {} </h1>".format(name)




if __name__=="__main__":
    app.run(debug=True) #autoreloads the server and better error messages