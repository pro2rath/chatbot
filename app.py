from flask import Flask, render_template, request, redirect, session
import mysql.connector
from flask_session import Session
from responses import get_response

app = Flask(__name__)
app.secret_key = 'secret123'
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="chat"
)
cursor = conn.cursor()

@app.route('/')
def home():
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cursor.fetchone()
        if user:
            session['username'] = username
            session['chat_history'] = []
            return redirect('/chat')
        else:
            return render_template('login.html', error="Invalid credentials")
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        return redirect('/login')
    return render_template('register.html')

@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if 'username' not in session:
        return redirect('/login')

    if 'chat_history' not in session:
        session['chat_history'] = []

    if request.method == 'POST':
        user_msg = request.form['message']
        bot_reply = get_response(user_msg)
        session['chat_history'].append(('You', user_msg))
        session['chat_history'].append(('Bot', bot_reply))
        session.modified = True

    return render_template('chat.html', chat_history=session['chat_history'])

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

if __name__ == '__main__':
    app.run(debug=True)
