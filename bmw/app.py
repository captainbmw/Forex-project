

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('templatesindex.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/register')
def register():
    return render_template('register.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
