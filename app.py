# pip freeze > requirements.txt
# .gitignore then /venv is added to the .gitignore file to prevent the virtual environment from being tracked by Git. This is a common practice to avoid committing unnecessary files and directories that can be easily recreated.

# create index route about and contact route 

from flask import Flask 

app = Flask(__name__)


@app.route("/", methods=["GET"])
@app.route("/index", methods=["GET"])
def index(): 
    return "<h1> Hello World </h1>"



@app.route("/about", methods=["GET"])
def about():
    return "<h1> About Page </h1>"

@app.route("/contact", methods=["GET"])
def contact():  
    return "<h1> Contact Page </h1>"        



if __name__ == "__main__":
    app.run(debug=True) 