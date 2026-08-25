from flask import Flask

app = Flask(__name__)

# 1. Root route
@app.route('/')
def hello_world():
    return "Hello World!"

# 2. Champion route
@app.route('/champion')
def champion():
    return "Champion!"

# 3. Dynamic name route
@app.route('/say/<name>')
def say_name(name):
    return f"Hi {name.capitalize()}!"

# 4. Repeat word route
@app.route('/repeat/<num>/<word>')
def repeat_word(num, word):
    return (word + " ") * int(num)

if __name__ == '__main__':
    app.run(debug=True)