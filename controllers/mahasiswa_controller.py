from flask import render_template, request, redirect, url_for
from app.models.mahasiswa import Mahasiswa
from app import db

def index():
    mahasiswa_list = Mahasiswa.query.all()
    return render_template('mahasiswa/index.html', mahasiswa=mahasiswa_list)

def create():
    if request.method == 'POST':
        nama = request.form['nama']
        jurusan = request.form['jurusan']
        mhs = Mahasiswa(nama=nama, jurusan=jurusan)
        db.session.add(mhs)
        db.session.commit()
        return redirect(url_for('mahasiswa_index'))
    return render_template('mahasiswa/create.html')

def edit(id):
    mhs = Mahasiswa.query.get_or_404(id)
    if request.method == 'POST':
        mhs.nama = request.form['nama']
        mhs.jurusan = request.form['jurusan']
        db.session.commit()
        return redirect(url_for('mahasiswa_index'))
    return render_template('mahasiswa/edit.html', mhs=mhs)

def delete(id):
    mhs = Mahasiswa.query.get_or_404(id)
    db.session.delete(mhs)
    db.session.commit()
    return redirect(url_for('mahasiswa_index'))
