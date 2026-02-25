from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

# This is our 'Magic Notebook' where we write down names and votes
votes = {}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('submit_vote')
def handle_vote(data):
    # Write the person's name and their vote in the notebook
    votes[data['user']] = data['vote']
    # Tell everyone "Hey! [Name] just voted!" (but keep the number a secret)
    emit('update_status', {'voters': list(votes.keys()), 'reveal': False}, broadcast=True)

@socketio.on('reveal_votes')
def reveal():
    # Only use numbers to find the average (skip the coffee cup!)
    numbers = [v for v in votes.values() if isinstance(v, int)]
    avg = sum(numbers) / len(numbers) if numbers else 0
    
    # Show everyone the notebook and the math!
    emit('update_status', {'votes': votes, 'reveal': True, 'average': round(avg, 1)}, broadcast=True)

@socketio.on('reset_votes')
def reset():
    global votes
    votes = {} # Erase the notebook for the next story
    emit('update_status', {'voters': [], 'reveal': False}, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True)

if __name__ == '__main__':
    # Change this line!
    socketio.run(app, host='0.0.0.0', port=5000)