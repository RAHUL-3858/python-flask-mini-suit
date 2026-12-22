from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "Welcome to Flask Application!"

@app.route('/bcode')
def bcode():
    return redirect(url_for('/Bcode.py'))


if __name__ == '__main__':
    app.run(debug=True)
