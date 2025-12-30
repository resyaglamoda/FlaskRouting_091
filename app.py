from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    data_received = None
    
    if request.method == 'POST':
        # Mendapatkan data dari form
        nama = request.form.get('nama', '').strip()
        email = request.form.get('email', '').strip()
        usia = request.form.get('usia', '').strip()
        pesan = request.form.get('pesan', '').strip()
        
        # Simpan data yang diterima
        data_received = {
            'nama': nama,
            'email': email,
            'usia': usia,
            'pesan': pesan
        }
        
        # Validasi sederhana
        if not nama:
            result = {'type': 'error', 'message': 'Nama harus diisi!'}
        elif not email:
            result = {'type': 'error', 'message': 'Email harus diisi!'}
        elif not email.count('@') == 1:
            result = {'type': 'error', 'message': 'Format email tidak valid!'}
        else:
            result = {
                'type': 'success', 
                'message': f'Data berhasil dikirim!',
                'data': data_received
            }
    
    return render_template('index.html', result=result, data=data_received)

@app.route('/api/submit', methods=['POST'])
def api_submit():
    """Endpoint API untuk menerima data POST (JSON)"""
    if request.is_json:
        data = request.get_json()
        
        # Validasi data
        if not data.get('nama'):
            return jsonify({'error': 'Nama diperlukan'}), 400
        
        # Proses data
        processed_data = {
            'nama': data.get('nama', ''),
            'email': data.get('email', ''),
            'usia': data.get('usia', ''),
            'pesan': data.get('pesan', ''),
            'timestamp': 'Data diterima pada: ' + request.method,
            'content_type': request.content_type
        }
        
        return jsonify({
            'status': 'success',
            'message': 'Data berhasil diproses via API',
            'data': processed_data
        }), 200
    
    return jsonify({'error': 'Content-Type harus application/json'}), 400

@app.route('/form-data', methods=['GET', 'POST'])
def form_data():
    """Halaman untuk melihat data yang telah dikirim"""
    if request.method == 'POST':
        # Ambil semua data dari form
        all_data = dict(request.form)
        
        # Tambahkan informasi metadata
        all_data['_metadata'] = {
            'method': request.method,
            'content_type': request.content_type,
            'total_fields': len(request.form)
        }
        
        return render_template('index.html', 
                             result={'type': 'info', 'message': 'Data form diterima!'},
                             form_data=all_data,
                             show_data=True)
    
    return render_template('index.html', show_data=False)

if __name__ == '__main__':
    app.run(debug=True, port=5000)