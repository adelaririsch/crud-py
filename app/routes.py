from app import create_app
from app.controllers import mahasiswa_controller
from flask import current_app as app

app.add_url_rule('/', 'mahasiswa_index', mahasiswa_controller.index)
app.add_url_rule('/create', 'mahasiswa_create', mahasiswa_controller.create, methods=['GET', 'POST'])
app.add_url_rule('/edit/<int:id>', 'mahasiswa_edit', mahasiswa_controller.edit, methods=['GET', 'POST'])
app.add_url_rule('/delete/<int:id>', 'mahasiswa_delete', mahasiswa_controller.delete)
