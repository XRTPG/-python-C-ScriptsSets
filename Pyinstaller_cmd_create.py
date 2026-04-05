from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QPushButton,QLineEdit,QFileDialog,QHBoxLayout,QVBoxLayout,QGroupBox,QTextEdit,QCheckBox,QFrame
import sys,os,json,time
class main(QWidget):
    def __init__(self,app):
        super().__init__()
        self.win_size = [int(app.primaryScreen().size().width()/2.2),int(app.primaryScreen().size().height()/2.2)]
        self.resize(self.win_size[0],self.win_size[1])
        self.place_()
        self.read_config()
        self.show()
        sys.exit(app.exec())
    
    def place_(self):
        self.vbox = QVBoxLayout(self)
        self.label = QLabel("Pyinstaller打包工具",self)
        self.group = QGroupBox("Attribution",self)
        self.groupvbox = QVBoxLayout(self.group)
        self.frame_up = QFrame(self.group)
        self.frame_down = QFrame(self.group)
        self.hbox_ = QHBoxLayout(self.frame_up)
        self.vbox_ = QVBoxLayout(self.frame_down)
        self.hbox = QHBoxLayout(self.group)
        self.check_1 = QCheckBox("-w",self.frame_up)
        self.check_2 = QCheckBox("-F",self.frame_up)
        self.check_3 = QCheckBox("-i",self.frame_up)
        self.check_4 = QCheckBox("-p",self.frame_up)
        self.line_1 = QLineEdit(self.frame_down)
        self.ibutton = QPushButton("↑ 🦝 | ICO PATH",self.frame_down)
        self.pbutton = QPushButton("↑ 📂 | PACKAGE PATH",self.frame_down)
        self.line_2 = QLineEdit(self.frame_down)
        self.filename = QLineEdit(self.frame_down)
        self.fbutton = QPushButton("↑ 📄 | FILE NAME PATH",self.frame_down)
        self.line_1.setDisabled(True)
        self.ibutton.setDisabled(True)
        self.line_2.setDisabled(True)
        self.pbutton.setDisabled(True)
        self.button = QPushButton("生成",self)
        self.text = QTextEdit(self)
        self.text.setPlaceholderText("Command is here")
        self.line_1.setPlaceholderText("ico path is here")
        self.line_2.setPlaceholderText("package path is here")
        self.filename.setPlaceholderText("filename path is here")
        self.vbox.addWidget(self.label)
        self.vbox.addWidget(self.group)
        self.vbox.addWidget(self.button)
        self.vbox.addWidget(self.text)
        self.groupvbox.addWidget(self.frame_up)
        self.groupvbox.addWidget(self.frame_down)
        self.hbox_.addWidget(self.check_1)
        self.hbox_.addWidget(self.check_2)
        self.hbox_.addWidget(self.check_3)
        self.hbox_.addWidget(self.check_4)
        self.vbox_.addWidget(self.line_1)
        self.vbox_.addWidget(self.ibutton)
        self.vbox_.addWidget(self.line_2)
        self.vbox_.addWidget(self.pbutton)
        self.vbox_.addWidget(self.filename)
        self.vbox_.addWidget(self.fbutton)
        self.button.clicked.connect(self.create_command)
        self.check_3.clicked.connect(lambda: self.check_change("-i"))
        self.check_4.clicked.connect(lambda: self.check_change("-p"))
        self.ibutton.clicked.connect(lambda: self.choose(1))
        self.pbutton.clicked.connect(lambda: self.choose(2))
        self.fbutton.clicked.connect(lambda: self.choose(3))
        
        
    def setstyle(self):
        self.line_1.setStyleSheet("QLineEdit{background-color:#C9C9BF}")
        self.line_2.setStyleSheet("QLineEdit{background-color:#C9C9A6}")
        self.ibutton.setStyleSheet("QPushButton{background-color:#C9C9BF}")
        self.pbutton.setStyleSheet("QPushButton{background-color:#C9C9A6}")
        
    def choose(self,sign):
        if sign == 1:
            ico_path, _ = QFileDialog.getOpenFileName(self,"ICO CHOOSE","./","ICO FILE(*.ico)")
            if ico_path:
                self.line_1.clear()
                self.line_1.setText(ico_path)
        if sign == 2:
            package_path = QFileDialog.getExistingDirectory(self,"PACKAGE CHOOSE","./")
            if package_path:
                self.line_2.clear()
                self.line_2.setText(package_path)
        if sign == 3:
            python_path, _ = QFileDialog.getOpenFileName(self,"PYTHON CHOOSE","./","PY FILE(*.py)")
            if python_path:
                self.filename.clear()
                self.filename.setText(python_path)
    def read_config(self):
        dict = { "-w":"false","-F": "false","-i":"false","-p":"false"    }
        if not os.path.exists("./config.json"):
            with open("./config.json","w",encoding="utf-8") as file:
                json.dump(dict,file,ensure_ascii = False,indent=4)
                file.close()
        else:
            with open("./config.json","r",encoding="utf-8") as file:
                config = json.load(file)
                if config["-w"]=="true":
                    self.check_1.setChecked(True)
                if config["-F"] =="true":
                    self.check_2.setChecked(True)
                if config["-i"] =="true":
                    self.check_3.setChecked(True)
                    self.line_1.setDisabled(False)
                    self.ibutton.setDisabled(False)
                if config["-p"] =="true":
                    self.check_4.setChecked(True)
                    self.line_2.setDisabled(False)
                    self.pbutton.setDisabled(False)
                file.close()
    def check_change(self,checkbutton):
        if checkbutton == "-i":
            self.line_1.setDisabled(not self.check_3.isChecked())
            self.ibutton.setDisabled(not self.check_3.isChecked())
        if checkbutton == "-p":
            self.line_2.setDisabled(not self.check_4.isChecked())
            self.pbutton.setDisabled(not self.check_4.isChecked())
    def closeEvent(self, event):
        save_dict = {
            "-w": "true" if self.check_1.isChecked() else "false",
            "-F": "true" if self.check_2.isChecked() else "false",
            "-i": "true" if self.check_3.isChecked() else "false",
            "-p": "true" if self.check_4.isChecked() else "false",
        }
        with open("./config.json", "w", encoding="utf-8") as f:
            json.dump(save_dict, f, ensure_ascii=False, indent=4)
        if os.path.exists("./pyinstallerToolLog.txt"):
            with open("./pyinstallerToolLog.txt","a",encoding="utf-8") as l:
                l.write("\n"+self.text.toPlainText())
        else:
            with open("./pyinstallerToolLog.txt","w",encoding="utf-8") as l:
                l.write(self.text.toPlainText())
        
        event.accept()
        
    def create_command(self):
        if self.filename.text()=="":
            self.filename.setFocus()
            if self.text.toPlainText() != "":
                self.text.append("\nPlease enter filename(without .py)")
            else:
                self.text.append("Please enter filename")
        else:
            command = "pyinstaller "
            if self.check_1.isChecked():
                command += "-w "
            if self.check_2.isChecked():
                command += "-F "
            if self.check_3.isChecked():
                command += "-i "
                if self.line_1.text() == "":
                    self.line_1.setFocus()
                    if self.text.toPlainText() == "":
                        self.text.append("Please enter ico path")
                        return
                    else:
                        self.text.append("\nPlease enter ico path")
                        return
                else:
                    command += f'"{self.line_1.text()}"' + " "
            if self.check_4.isChecked():
                command += "-p "
                if self.line_2.text() == "":
                    self.line_2.setFocus()
                    if self.text.toPlainText() == "":
                        self.text.append("Please enter package path")
                        return
                    else:
                        self.text.append("\nPlease enter package path")
                        return
                else:
                    command += f'"{self.line_2.text()}"' + " "
            command += f'"{self.filename.text()}"'
            time_content = time.strftime("[%Y/%m/%d/%H:%M:%S]", time.localtime())
            command = time_content + " | " + command
            if self.text.toPlainText() == "":
                self.text.append(command)
            else:
                self.text.append("\n"+command)
app = QApplication([])
main(app)
