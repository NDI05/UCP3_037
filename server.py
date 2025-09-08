import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "perpus.db"

def connection_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connection_db()
    conn.execute('''
    CREATE TABLE IF NOT EXISTS peminjaman(
    id_peminjaman INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_peminjam VARCHAR(100) NOT NULL,
    nama_buku VARCHAR(100) NOT NULL,
    tanggal_peminjaman date NOT NULL,
    tanggal_pengembalian date NOT NULL
    )
    ''')

@app.route('/')
def index():
    conn = connection_db()
    books = conn.execute("SELECT * FROM peminjaman").fetchall()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        namaP = request.form['namaP']
        namaB = request.form['namaB']
        tanggalPm = request.form['tanggalPm']
        tanggalPn = request.form['tanggalPn']
        conn = connection_db()
        conn.execute("INSERT INTO Peminjaman (nama_peminjam, nama_buku, tanggal_peminjaman, tanggal_pengembalian) VALUES (?, ?, ?, ?)", (namaP, namaB, tanggalPm, tanggalPn))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id_peminjaman>', methods=['GET', 'POST'])
def edit_book(id_peminjaman):
    conn = connection_db()
    book = conn.execute("SELECT * FROM Peminjaman WHERE id_peminjaman = ?", (id_peminjaman,)).fetchone()
    if not book:
        return "Book not found", 404
    
    if request.method == 'POST':
        namaP = request.form['namaP']
        namaB = request.form['namaB']
        tanggalPm = request.form['tanggalPm']
        tanggalPn = request.form['tanggalPn']
        conn.execute("UPDATE peminjaman SET nama_peminjam = ?, nama_buku = ?, tanggal_peminjaman = ?, tanggal_pengembalian = ? WHERE id_peminjaman = ?", (namaP, namaB, tanggalPm, tanggalPn, id_peminjaman))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('edit.html', book=book)

@app.route('/delete/<int:id_peminjaman>')
def delete_book(id_peminjaman):
    conn = connection_db()
    conn.execute("DELETE FROM peminjaman WHERE id_peminjaman = ?", (id_peminjaman,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)