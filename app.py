from flask import Flask, jsonify, request, send_from_directory, Response
from flask_cors import CORS
import json
import os

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

DATA_FILE = 'data.json'
ADMIN_PASSWORD = 'jetun@2025'
CERT_FOLDER = 'certificates'

os.makedirs(CERT_FOLDER, exist_ok=True)

def read_data():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

# ── Serve Frontend ──────────────────────────────────────────────
@app.route('/')
def index():
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    return Response(content, mimetype='text/html; charset=utf-8')

# ── Serve Certificate Files ─────────────────────────────────────
@app.route('/certificates/<filename>')
def serve_certificate(filename):
    return send_from_directory(CERT_FOLDER, filename)

# ── Upload Certificate File ─────────────────────────────────────
@app.route('/api/upload-certificate', methods=['POST'])
def upload_certificate():
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': 'Empty filename'}), 400
    # Only allow PDFs and images
    allowed = {'.pdf', '.png', '.jpg', '.jpeg'}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in allowed:
        return jsonify({'success': False, 'message': 'Only PDF/image files allowed'}), 400
    safe_name = file.filename.replace(' ', '_')
    file.save(os.path.join(CERT_FOLDER, safe_name))
    return jsonify({'success': True, 'url': f'/certificates/{safe_name}'})

# ── Auth ────────────────────────────────────────────────────────
@app.route('/api/auth', methods=['POST'])
def auth():
    body = request.get_json()
    if body.get('password') == ADMIN_PASSWORD:
        return jsonify({'success': True})
    return jsonify({'success': False, 'message': 'Wrong password'}), 401

# ── GET All Data ────────────────────────────────────────────────
@app.route('/api/resume', methods=['GET'])
def get_resume():
    return jsonify(read_data())

# ── Personal ────────────────────────────────────────────────────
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

# ── Skills ──────────────────────────────────────────────────────
@app.route('/api/resume/skills', methods=['PUT'])
def update_skills():
    data = read_data()
    data['skills'] = request.get_json()
    write_data(data)
    return jsonify({'success': True})

# ── Projects ────────────────────────────────────────────────────
@app.route('/api/resume/projects', methods=['POST'])
def add_project():
    data = read_data()
    data['projects'].append(request.get_json())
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

# ── Certificates ─────────────────────────────────────────────────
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

# ── Education ────────────────────────────────────────────────────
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

# ── Strengths ────────────────────────────────────────────────────
@app.route('/api/resume/strengths', methods=['PUT'])
def update_strengths():
    data = read_data()
    data['strengths'] = request.get_json().get('strengths', [])
    write_data(data)
    return jsonify({'success': True})

# ── Coursework ───────────────────────────────────────────────────
@app.route('/api/resume/coursework', methods=['PUT'])
def update_coursework():
    data = read_data()
    data['coursework'] = request.get_json().get('coursework', [])
    write_data(data)
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
