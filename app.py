from flask import Flask, render_template
from flask_socketio import SocketIO, send
import openai

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")  # Allow cross-origin

# Replace with your OpenAI API key
openai.api_key = "YOUR_OPENAI_API_KEY"

@app.route('/')
def home():
    return render_template('index.html')

@socketio.on('message')
def handle_message(msg):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": msg}]
    )
    answer = response['choices'][0]['message']['content']
    send(answer, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)

