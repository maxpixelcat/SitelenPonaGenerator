import os
import json
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QLabel, QPushButton
from PySide6.QtGui import QFontDatabase, QFont


class SitelenPonaGen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Text to Sitelen Pona Generator')

        #containers
        self.main_layout = QVBoxLayout(self)
        self.output_layout = QHBoxLayout()
        self.button_layout = QHBoxLayout()

        #widgets
        self.input_box = QLineEdit()
        self.output_box = QLabel('󱥠󱥔󱤎')
        self.copy_button = QPushButton('Copy')
        self.confirm_button = QPushButton('Transliterate')
        self.clear_button = QPushButton('Clear')

        #construction
        self.main_layout.addWidget(self.input_box)
        self.main_layout.addLayout(self.output_layout)
        self.main_layout.addLayout(self.button_layout)
        self.output_layout.addWidget(self.output_box, 10)
        self.output_layout.addWidget(self.copy_button, 1)
        self.button_layout.addWidget(self.confirm_button)
        self.button_layout.addWidget(self.clear_button)

        #events
        self.confirm_button.pressed.connect(self.transliterate)
        self.clear_button.pressed.connect(self.clear_text)
        self.copy_button.pressed.connect(self.copy_output)


        #misc
        self.dict_file = 'sitelen-pona-dict-sort.json'
        if not os.path.isfile(self.dict_file):
            print('Issue locating Glyph JSON file.\nExpected at {self.dict_file}')
            exit(0)
        self.mapping = {}
        with open(self.dict_file, 'rt') as file:
            self.mapping = json.load(file)
        if self.mapping == {}:
            print('Issue loading Glyph JSON file.')
            exit(0)

    def transliterate(self):
            
        box_text = self.input_box.text()
        words = box_text.lower().split(' ')
        result = ''
        for word in words:
            if word in self.mapping:
                result = result + str(self.mapping[word])
            else:
                result = result + word.upper()
            
        self.output_box.setText(result)
    
    def clear_text(self):
        self.input_box.setText('')
        self.output_box.setText('')
    
    def copy_output(self):
        QApplication.clipboard().setText(self.output_box.text())

if __name__ == '__main__':
    app = QApplication([])
    font_file = '../../.local/share/fonts/n/nasin_nanpa_5.0.0_beta.3_Helvetica.otf'
    font_id = QFontDatabase.addApplicationFont(font_file)
    families = QFontDatabase.applicationFontFamilies(font_id)
    if families != []:
        app.setFont(QFont(families[0]))
    else:
        print('There was an issue loading the font file.\nExpected at {font_file}')
    win = SitelenPonaGen()
    win.resize(800,100)
    win.show()
    app.exec()
