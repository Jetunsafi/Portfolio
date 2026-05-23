from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import json
import os

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

DATA_FILE = 'data.json'
ADMIN_PASSWORD = 'jetun@2025'  # Change this to your own password!

def read_data():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def write_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# ─── Serve Frontend ───────────────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('templates', 'index.html')

# ─── Auth ─────────────────────────────────────────────────────────
@app.route('/api/auth', methods=['POST'])
def auth():
    body = request.get_json()
    if body.get('password') == ADMIN_PASSWORD:
        return jsonify({'success': True})
    return jsonify({'success': False, 'message': 'Wrong password'}), 401

# ─── GET All Data ─────────────────────────────────────────────────
@app.route('/api/resume', methods=['GET'])
def get_resume():
    return jsonify(read_data())

# ─── UPDATE Personal Info ─────────────────────────────────────────
@app.route('/api/resume/personal', methods=['PUT'])
def update_personal():
    data = read_data()
    data['personal'] = request.get_json()
    write_data(data)
    return jsonify({'success': True})

@app.route('/api/resume/about', methods=['PUT'])
def update_about():
    data = read_data()
    data['about'] = request.get_json().get('about', '')
    write_data(data)
    return jsonify({'success': True})

# ─── SKILLS ───────────────────────────────────────────────────────
@app.route('/api/resume/skills', methods=['PUT'])
def update_skills():
    data = read_data()
    data['skills'] = request.get_json()
    write_data(data)
    return jsonify({'success': True})

# ─── PROJECTS ─────────────────────────────────────────────────────
@app.route('/api/resume/projects', methods=['GET'])
def get_projects():
    return jsonify(read_data()['projects'])

@app.route('/api/resume/projects', methods=['POST'])
def add_project():
    data = read_data()
    project = request.get_json()
    data['projects'].append(project)
    write_data(data)
    return jsonify({'success': True})

@app.route('/api/resume/projects/<int:index>', methods=['PUT'])
def update_project(index):
    data = read_data()
    data['projects'][index] = request.get_json()
    write_data(data)
    return jsonify({'success': True})

@app.route('/api/resume/projects/<int:index>', methods=['DELETE'])
def delete_project(index):
    data = read_data()
    data['projects'].pop(index)
    write_data(data)
    return jsonify({'success': True})

# ─── CERTIFICATES ─────────────────────────────────────────────────
@app.route('/api/resume/certificates', methods=['POST'])
def add_certificate():
    data = read_data()
    data['certificates'].append(request.get_json())
    write_data(data)
    return jsonify({'success': True})

@app.route('/api/resume/certificates/<int:index>', methods=['DELETE'])
def delete_certificate(index):
    data = read_data()
    data['certificates'].pop(index)
    write_data(data)
    return jsonify({'success': True})

# ─── EDUCATION ────────────────────────────────────────────────────
@app.route('/api/resume/education', methods=['POST'])
def add_education():
    data = read_data()
    data['education'].append(request.get_json())
    write_data(data)
    return jsonify({'success': True})

@app.route('/api/resume/education/<int:index>', methods=['DELETE'])
def delete_education(index):
    data = read_data()
    data['education'].pop(index)
    write_data(data)
    return jsonify({'success': True})

# ─── STRENGTHS ────────────────────────────────────────────────────
@app.route('/api/resume/strengths', methods=['PUT'])
def update_strengths():
    data = read_data()
    data['strengths'] = request.get_json().get('strengths', [])
    write_data(data)
    return jsonify({'success': True})

# ─── COURSEWORK ───────────────────────────────────────────────────
@app.route('/api/resume/coursework', methods=['PUT'])
def update_coursework():
    data = read_data()
    data['coursework'] = request.get_json().get('coursework', [])
    write_data(data)
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
