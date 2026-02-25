from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

votes = {}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('submit_vote')
def handle_vote(data):
    votes[data['user']] = data['vote']
    emit('update_status', {'voters': list(votes.keys()), 'reveal': False}, broadcast=True)

@socketio.on('reveal_votes')
def reveal():
    # Since we removed the emoji, every vote will be a number
    numbers = [v for v in votes.values()]
    avg = sum(numbers) / len(numbers) if numbers else 0
    
    emit('update_status', {'votes': votes, 'reveal': True, 'average': round(avg, 1)}, broadcast=True)

@socketio.on('reset_votes')
def reset():
    global votes
    votes = {}
    emit('update_status', {'voters': [], 'reveal': False}, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)