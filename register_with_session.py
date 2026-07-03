from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your-secret-key'  # Ganti dengan kunci rahasia yang kuat

@app.route('/')
def index():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']

    # Validasi data pendaftaran
    if not username or not email or not password:
        return 'Mohon isi semua field pendaftaran'

    # Simpan data pendaftaran dalam sesi (session)
    session['username'] = username
    session['email'] = email
    session['password'] = password

    # Lanjutkan proses pendaftaran, misalnya kirim email verifikasi

    return redirect(url_for('confirmation'))

@app.route('/confirmation')
def confirmation():
    # Ambil data pendaftaran dari sesi (session)
    username = session.get('username')
    email = session.get('email')
    password = session.get('password')

    # Periksa apakah data pendaftaran lengkap
    if not username or not email or not password:
        return redirect(url_for('index'))

    # Tampilkan halaman konfirmasi pendaftaran dengan data pendaftaran
    return render_template('confirmation.html', username=username, email=email)

if __name__ == '__main__':
    app.run(debug=True)
