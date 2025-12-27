from flask import Flask, render_template,request,url_for

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')
                           


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    msg = ''
    if request.method == 'POST':
        msg = 'Message sent successfully!'
    return render_template('contact.html', msg=msg)


@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if request.method == 'POST':
        msg = 'Login successful (simulated)'
    return render_template('login.html', msg=msg)


@app.route('/register', methods=['GET', 'POST'])
def register():
    msg = ''
    if request.method == 'POST':
        msg = 'Registration successful (simulated)'
    return render_template('register.html', msg=msg)

if __name__ == '__main__':
    app.run(debug=True)