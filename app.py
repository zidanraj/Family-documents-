import os
import uuid
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from pymongo import MongoClient
import cloudinary
import cloudinary.uploader

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'raj-ultra-secret-9x')

APP_PASSWORD = os.environ.get('APP_PASSWORD', 'raj123')
MEMBERS = ['ZIDAN', 'ARIZ', 'GULAM', 'AAYSHA']

# ── Mongo (metadata) ──────────────────────────────────────
client = MongoClient(os.environ.get('MONGO_URI'))
db = client['raj_documents']
docs_collection = db['documents']

# ── Cloudinary (files) ────────────────────────────────────
cloudinary.config(
    cloud_name=os.environ.get('CLOUDINARY_CLOUD_NAME'),
    api_key=os.environ.get('CLOUDINARY_API_KEY'),
    api_secret=os.environ.get('CLOUDINARY_API_SECRET'),
    secure=True
)

MEMBER_COLORS = {
    'ZIDAN':  {'primary': '#00d4ff', 'glow': 'rgba(0,212,255,0.35)',  'grad': 'linear-gradient(135deg,#00d4ff22,#005f7f44)'},
    'ARIZ':   {'primary': '#00ff88', 'glow': 'rgba(0,255,136,0.35)',  'grad': 'linear-gradient(135deg,#00ff8822,#007a4044)'},
    'GULAM':  {'primary': '#9d4edd', 'glow': 'rgba(157,78,221,0.35)', 'grad': 'linear-gradient(135deg,#9d4edd22,#4a007a44)'},
    'AAYSHA': {'primary': '#ff006e', 'glow': 'rgba(255,0,110,0.35)',  'grad': 'linear-gradient(135deg,#ff006e22,#7a003544)'},
}


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('authenticated'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        if request.form.get('password', '') == APP_PASSWORD:
            session['authenticated'] = True
            return redirect(url_for('dashboard'))
        error = 'Wrong password.'
    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('index.html', members=MEMBERS, colors=MEMBER_COLORS)


@app.route('/member/<member_name>')
@login_required
def member_view(member_name):
    mn = member_name.upper()
    if mn not in MEMBERS:
        return redirect(url_for('dashboard'))
    docs = list(docs_collection.find({'member': mn}).sort('created_at_raw', -1))
    for d in docs:
        d['_id'] = str(d['_id'])
    return render_template('member.html', member=mn, docs=docs, color=MEMBER_COLORS[mn])


@app.route('/upload/<member_name>', methods=['POST'])
@login_required
def upload_file(member_name):
    mn = member_name.upper()
    if mn not in MEMBERS:
        return jsonify({'error': 'Invalid member'}), 400

    doc_name = request.form.get('doc_name', 'Untitled')
    file = request.files.get('file')
    if not file:
        return jsonify({'error': 'No file'}), 400

    result = cloudinary.uploader.upload(
        file,
        folder=f"raj_documents/{mn.lower()}",
        resource_type="auto"
    )

    entry = {
        'id': str(uuid.uuid4()),
        'member': mn,
        'name': doc_name,
        'url': result['secure_url'],
        'public_id': result['public_id'],
        'type': 'image' if result.get('resource_type') == 'image' else 'file',
        'ext': result.get('format', ''),
        'created_at': datetime.now().strftime('%d %b %Y, %I:%M %p'),
        'created_at_raw': datetime.now()
    }
    docs_collection.insert_one(entry)
    entry.pop('_id', None)
    entry.pop('created_at_raw', None)
    return jsonify({'success': True, 'doc': entry})


@app.route('/camera/<member_name>', methods=['POST'])
@login_required
def camera_capture(member_name):
    mn = member_name.upper()
    if mn not in MEMBERS:
        return jsonify({'error': 'Invalid member'}), 400

    payload = request.get_json()
    image_data = payload.get('image_data', '')
    doc_name = payload.get('doc_name', 'Camera Capture')
    if not image_data:
        return jsonify({'error': 'No image data'}), 400

    result = cloudinary.uploader.upload(
        image_data,
        folder=f"raj_documents/{mn.lower()}",
        resource_type="image"
    )

    entry = {
        'id': str(uuid.uuid4()),
        'member': mn,
        'name': doc_name,
        'url': result['secure_url'],
        'public_id': result['public_id'],
        'type': 'image',
        'ext': 'jpg',
        'created_at': datetime.now().strftime('%d %b %Y, %I:%M %p'),
        'created_at_raw': datetime.now()
    }
    docs_collection.insert_one(entry)
    entry.pop('_id', None)
    entry.pop('created_at_raw', None)
    return jsonify({'success': True, 'doc': entry})


@app.route('/rename/<member_name>/<doc_id>', methods=['POST'])
@login_required
def rename_doc(member_name, doc_id):
    new_name = request.get_json().get('name', 'Untitled')
    docs_collection.update_one({'id': doc_id}, {'$set': {'name': new_name}})
    return jsonify({'success': True})


@app.route('/delete/<member_name>/<doc_id>', methods=['DELETE'])
@login_required
def delete_doc(member_name, doc_id):
    doc = docs_collection.find_one({'id': doc_id})
    if doc:
        try:
            cloudinary.uploader.destroy(
                doc['public_id'],
                resource_type='image' if doc['type'] == 'image' else 'raw'
            )
        except Exception:
            pass
        docs_collection.delete_one({'id': doc_id})
    return jsonify({'success': True})


@app.route('/search/<member_name>')
@login_required
def search_docs(member_name):
    mn = member_name.upper()
    query = request.args.get('q', '')
    filt = {'member': mn}
    if query:
        filt['name'] = {'$regex': query, '$options': 'i'}
    docs = list(docs_collection.find(filt).sort('created_at_raw', -1))
    for d in docs:
        d['_id'] = str(d['_id'])
    return jsonify({'docs': docs})


if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
