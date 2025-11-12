
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton,
              QLabel,QListWidget, QLineEdit, QTextEdit, QHBoxLayout, QVBoxLayout, QInputDialog,QFormLayout)
import json


app = QApplication([])
notes_win = QWidget()
notes_win.resize(966, 600)
notes_win.setWindowTitle('Aplikasi smart notes')

list_notes = QListWidget()
list_notes_label = QLabel('Judul Catatan')
button_note_create = QPushButton('Buat Catatan')
button_note_save = QPushButton('Simpan Catatan')
button_note_del = QPushButton('Hapus Catatan')
list_tags = QListWidget()
list_tags_label = QLabel('Daftar Kata Kunci')
field_tag = QLineEdit('')
field_tag.setPlaceholderText('Masukan Kata Kunci...')
field_text = QTextEdit()
button_tag_add = QPushButton('add kata kunci')
button_tag_del = QPushButton('del kata kunci')
button_tag_search = QPushButton('cari kata kunci')

layout_notes = QHBoxLayout()
col_1 = QVBoxLayout()
col_1.addWidget(field_text)

col_2= QVBoxLayout()
col_2.addWidget(list_notes)
col_2.addWidget(list_notes)
row_1 = QHBoxLayout()
row_1.addWidget(button_note_create)
row_1.addWidget(button_note_del)
row_2 = QHBoxLayout()
row_2.addWidget(button_note_save)
col_2.addLayout(row_1)
col_2.addLayout(row_2)

col_2.addWidget(list_tags_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)
row_3 = QHBoxLayout()
row_3.addWidget(button_tag_add)
row_3.addWidget(button_tag_del)
row_4 = QHBoxLayout()
row_4.addWidget(button_tag_search)
col_2.addLayout(row_3)
col_2.addLayout(row_4)
layout_notes.addLayout(col_1, stretch=2)
layout_notes.addLayout(col_2,stretch=1)
notes_win.setLayout(layout_notes)

def show_note():
    key =list_notes.selectedItems()[0].text()
    print(key)
    field_text.setText(notes[key]['text'])
    list_tags.clear()
    list_tags.addItems(notes[key]['tags'])

def add_note():
    note_name, ok = QInputDialog.getText(notes_win , 'Menambah Catatan', 'Nama Catatan:')
    if ok and note_name != "":
        notes[note_name] = {'text' : "", 'tags' : []}
        list_notes.addItem(note_name)
        list_tags.addItems(notes[note_name]['tags'])
        print(notes)

def save_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notes[key]['text'] = field_text.toPlainText()
        with open('data.json', 'w') as file:
            json.dump(notes, file, sort_keys = True)
        print(notes)
    else:
        print('Judul catatan tidak ada yg di pilih')

def del_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        del notes[key]
        list_notes.clear()
        list_tags.clear()
        field_text.clear()
        list_notes.addItems(notes)
        with open("data.json", "w") as file:
            json.dump(notes, file, sort_keys=True)
        print(notes)
    else:        
         print("Note to delete is not selected!")

def add_tags():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = field_tag.text()
        if not tag in notes[key]['tags']:
            list_tags.addItem(tag)
            notes[key]['tags'].append(tag)
            field_tag.clear()
        with open('data.json', 'w') as file:
            json.dump(notes, file, sort_keys=True)
        print(notes)
    else:
        print('tidak ada judul catatan yang dipilih!')

def search_tag():
    print(button_tag_search.text())
    tag = field_tag.text()
    if button_tag_search.text() == 'cari kata kunci' and tag:
        print(tag)
        notes_filtered = {}
        for note in notes:
            if tag in notes[note]['tags']:
                notes_filtered[note] = notes[note]
        button_tag_search.setText('Reset Pencarian')
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes_filtered)
        print(button_tag_search.text())
    elif button_tag_search.text() == 'Reset Pencarian':
        field_tag.clear()
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes)
        button_tag_search.setText('cari kata kunci')
        print(button_tag_search.text())

button_note_del.clicked.connect(del_note)

list_notes.itemClicked.connect(show_note)
button_note_create.clicked.connect(add_note)
button_note_save.clicked.connect(save_note)
button_tag_add.clicked.connect(add_tags)
button_tag_search.clicked.connect(search_tag)
notes_win.show()
with open('data.json', 'r') as file:
    notes = json.load(file)
list_notes.addItems(notes)

app.exec()
