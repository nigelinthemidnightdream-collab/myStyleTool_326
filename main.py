from PySide6 import QtCore, QtGui, QtWidgets
from shiboken6 import wrapInstance
import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = 'C:/Users/jajap/OneDrive/Documents/maya/2026/scripts'

class myStyleToolDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('My Tool')
        self.resize(300, 100)

        self.mainLayout = QtWidgets.QVBoxLayout()
        self.setLayout(self.mainLayout)
        self.setStyleSheet('background-color: #BF2604;')

        self.imageLabel = QtWidgets.QLabel()
        self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/myStyleTool/Smiley.png")
        scaled_pixmap = self.imagePixmap.scaled(
        	QtCore.QSize(110,110),
        	QtCore.Qt.KeepAspectRatio,
        	QtCore.Qt.SmoothTransformation

        )

        self.imageLabel.setPixmap(scaled_pixmap)
        self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.mainLayout.addWidget(self.imageLabel)

        self.nameLayout = QtWidgets.QHBoxLayout()
        self.mainLayout.addLayout(self.nameLayout)
        self.nameLabel = QtWidgets.QLabel('Name: ')
        self.nameLineEdit = QtWidgets.QLineEdit()
        self.nameLayout.addWidget(self.nameLabel)
        self.nameLayout.addWidget(self.nameLineEdit)

        self.buttonLayout = QtWidgets.QHBoxLayout()
        self.mainLayout.addLayout(self.buttonLayout)
        self.createButton = QtWidgets.QPushButton('🐛 Create')
        self.createButton.setStyleSheet(
        	'''
        		QPushButton {
        			background-color: #D1D0F2;
        			color: black;
        			border-radius: 10px;
        			font-size: 16px;
        			padding: 8px;
        			font-family:Papyrus;
        			font-weight: bold;
        		}
        		QPushButton:hover {
        			background-color: white;
        		}
        		QPushButton:pressed{
        			background-color: #0D0D0D;
        		}
        	'''
        	)

        self.cancelButton = QtWidgets.QPushButton('🦐 Cancel')
        self.cancelButton.setStyleSheet(
        	'''
        		QPushButton {
        			background-color: #D1D0F2;
        			color: black;
        			border-radius: 10px;
        			font-size: 16px;
        			padding: 8px;
        			font-family:Papyrus;
        			font-weight: bold;
        		}
        		QPushButton:hover {
        			background-color: white;
        		}
        		QPushButton:pressed{
        			background-color: #0D0D0D;
        		}
        	'''
        	)
        self.buttonLayout.addWidget(self.createButton)
        self.buttonLayout.addWidget(self.cancelButton)

def run():
    global ui
    try:
        ui.close()
    except:
        pass

    ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
    ui = myStyleToolDialog(parent=ptr)
    ui.show()
