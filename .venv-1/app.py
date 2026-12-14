from flask import flask
app=Flask(__name__)
@app.route(rule="/")
def home():
    return"<h1>college FAQ Helper</h1><p> it works.</p>"
if__name__=="__main__":
    app.run(debug=true)
         