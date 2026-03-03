from flask import Flask
app = Flask(__name__)

@app.route("/")
def login():
    return "login page"

@app.route('/about')
def about():
    return "about page"

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5000)