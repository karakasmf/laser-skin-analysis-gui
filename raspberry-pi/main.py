#pyuic5 tabGUI.ui -o tabGUI.py

import sys
from PyQt5 import QtWidgets,QtGui,QtCore
from PyQt5.QtCore import Qt,QTimer
from tabGUI import Ui_MainWindow
import os
from PyQt5.QtWidgets import QTreeWidgetItem
from PyQt5.QtGui import QIcon
import cv2
from datetime import date,datetime
import imageProcess
import xlsxwriter
import pandas as pd
import openpyxl
import shutil
from Mykeyboard import Ui_Form
from EditPerson import Ui_Dialog
from newPerson import Ui_KisiEkle
from settings import Ui_Override

# Patient folders (Hastalar/<ID number>/) are kept next to this file.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

## picamera imports
#import time
#import picamera
#import picamera.array

class settings(QtWidgets.QDialog):
    def __init__(self):
        super(settings, self).__init__()
        self.settingui=Ui_Override()
        self.settingui.setupUi(self)
        Flags = QtCore.Qt.WindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setWindowFlags(Flags)
        self.settingui.cancelButton.clicked.connect(self.cancelButtonAction)
        self.keyboardInit()
        self.showFullScreen()
    def keyboardInit(self):
        self.settingui.pushButton.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_2.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_3.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_4.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_5.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_6.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_7.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_8.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_9.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_10.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_11.clicked.connect(self.keyboardAction)
        self.settingui.pushButton_12.clicked.connect(self.keyboardAction)
    def cancelButtonAction(self):
        self.close()
    def keyboardAction(self):
        letter = self.sender()
        letter = letter.text()
        if letter != '<-':
            if letter != 'Enter':
                self.settingui.passwordEdit.setText(self.settingui.passwordEdit.text() + letter)
            elif self.settingui.passwordEdit.text() == "2021":
                QtWidgets.QApplication.quit()
            else:
                msg=QtWidgets.QMessageBox()
                msg.setWindowTitle("Uyarı!!")
                msg.setText("Hatalı Şifre Girdiniz!!!")
                msg.exec_()
        else:
            last = self.settingui.passwordEdit.text()
            last = last[:-1]
            self.settingui.passwordEdit.setText(last)
class keyBoard(QtWidgets.QWidget):
    def __init__(self):
        super(keyBoard,self).__init__()
        self.keyBrd = Ui_Form()
        self.keyBrd.setupUi(self)
        Flags = QtCore.Qt.WindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setWindowFlags(Flags)
        self.showFullScreen()
class EditPanel(QtWidgets.QDialog):
    def __init__(self):
        super(EditPanel,self).__init__()
        self.editPanel=Ui_Dialog()
        self.editPanel.setupUi(self)
        self.editPanel.NameLine.setReadOnly(True)
        self.editPanel.SurnameLine.setReadOnly(True)
        self.editPanel.TelephoneLine.setReadOnly(True)
        self.editPanel.pushButton.clicked.connect(self.closeButtonAction)
        Flags = QtCore.Qt.WindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setWindowFlags(Flags)
        self.linePick=0
        self.showFullScreen()
    def closeButtonAction(self):
        self.close()
class NewPanel(QtWidgets.QDialog):
    def __init__(self):
        super(NewPanel, self).__init__()
        self.newPanel=Ui_KisiEkle()
        self.newPanel.setupUi(self)
        Flags = QtCore.Qt.WindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setWindowFlags(Flags)
        self.newPanel.TelephoneLine.setReadOnly(True)
        self.newPanel.NameLine.setReadOnly(True)
        self.newPanel.SurnameLine.setReadOnly(True)
        self.newPanel.IDNumberLine.setReadOnly(True)
        self.newPanel.closeButton.clicked.connect(self.closeButtonAction)
        self.linePick=0
        self.showFullScreen()
    def closeButtonAction(self):
        self.close()
class myGUI(QtWidgets.QMainWindow):
    def __init__(self):
        super(myGUI,self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.timer=QTimer()
        self.timer.timeout.connect(self.tablock)
        self.timer.start(1000)
        self.timerListUpdate=QTimer()
        self.timerListUpdate.timeout.connect(self.selectedPersonAction)
        self.ui.newPersonButton.clicked.connect(self.newPersonButtonAction)
        self.timerCamera = QTimer()
        self.timerCamera.timeout.connect(self.getImageFromCamera)
        self.ui.allPersonTree.itemClicked.connect(self.personSelectedAction)
        self.ui.selectedPersonTree.itemClicked.connect(self.selectedPersonAction)
        self.ui.selectedPersonTreeRef.itemClicked.connect(self.imageProcessTreeAction)
        self.ui.tabWidget.setTabEnabled(1,False)
        self.ui.tabWidget.setTabEnabled(2,False)
        self.ui.tabWidget.tabBarClicked.connect(self.closeCameraAction)
        self.ui.takePhotoButton.clicked.connect(self.takePhotoButtonAction)
        #self.ui.takeProfilePhotoButton.clicked.connect(self.takeProfilePhotoButtonAction)
        self.selectedPerson = None
        self.selectedFolder = ''
        self.ui.analyzeButton.clicked.connect(self.analyzeButtonAction)
        self.selectPersonButtonAction()
        self.ui.personTable.setColumnWidth(0,100)
        self.ui.personTable.setColumnWidth(1, 100)
        self.ui.personTable.setColumnWidth(2, 127)
        self.ui.personTable.setDisabled(True)
        self.ui.editPersonButton.clicked.connect(self.personTableEdit)
        self.ui.deletePersonButton.clicked.connect(self.deletePersonAction)
        self.ui.deletephoto.clicked.connect(self.deletephotoAction)
        self.ui.photoShowButton.clicked.connect(self.photoShowButtonAction)
        self.ui.showSelectedImageButton.clicked.connect(self.imageProcessPhotoShowButtonAction)
        self.keyboard = keyBoard()
        self.keyboardButtonConnect()
        Flags=QtCore.Qt.WindowFlags(QtCore.Qt.FramelessWindowHint)
        self.setWindowFlags(Flags)
        self.ui.searcLineKeyboardButton.clicked.connect(self.keyboardshowAction)
        self.ui.settingsButton.clicked.connect(self.settingsButtonAction)
        self.showFullScreen()
        self.keyboard.hide()
        self.ui.allPersonTree.setIconSize(QtCore.QSize(30,30))
        self.ui.selectedPersonTree.setIconSize(QtCore.QSize(30,30))
        self.ui.selectedPersonTreeRef.setIconSize(QtCore.QSize(30,30))

        #self.camera=picamera.PiCamera()
        #zoom ayarı
        #self.camera.zoom=(50/100.,50/100.,1.0,1.0)
        #self.camera.contrast = 100
        #self.camera.resolution = (640,480)
        #time.sleep(0.1)
        #self.stream=picamera.array.PiRGBArray(self.camera,size=(640,480))
        #time.sleep(0.1)
        self.ui.startCameraButton.clicked.connect(self.startCameraAction)
        self.capture=cv2.VideoCapture(0)
        self.videoImage=None
    def settingsButtonAction(self):
        self.setting=settings()
        self.setting.show()
    def ndyagButtonAction(self):

        self.ui.analyzeButton.show()
        self.ui.skinLabel.show()
        self.ui.skinColorButton.show()
        self.ui.lesionTatooButton.show()
        self.ui.moleLabel.show()
        self.ui.pulsedurResLabel.hide()
        self.ui.pulseLabel.hide()
        self.ui.freqLabel.show()
        self.ui.freqResultLabel.show()
        self.ui.jouleLabel.show()
        self.ui.jouleResLabel.show()
    def photoShowButtonAction(self):
        if not self.ui.selectedPersonTree.currentItem() == None:
            imagepath=self.patientFolder + '/' +self.ui.selectedPersonTree.currentItem().text(0)
            a=cv2.imread(imagepath)
            a=cv2.resize(a,(640,480),interpolation=cv2.INTER_AREA)
            cv2.namedWindow("selected", cv2.WND_PROP_FULLSCREEN)
            cv2.setWindowProperty("selected",cv2.WND_PROP_FULLSCREEN,cv2.WINDOW_FULLSCREEN)
            cv2.imshow('selected',a)
            cv2.setMouseCallback('selected',self.closeImage)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    def imageProcessPhotoShowButtonAction(self):
        if not self.ui.selectedPersonTreeRef.currentItem() == None:
            imagepath=self.patientFolder + '/' +self.ui.selectedPersonTreeRef.currentItem().text(0)
            a=cv2.imread(imagepath)
            a=cv2.resize(a,(640,480),interpolation=cv2.INTER_AREA)
            cv2.namedWindow("selected", cv2.WND_PROP_FULLSCREEN)
            cv2.setWindowProperty("selected",cv2.WND_PROP_FULLSCREEN,cv2.WINDOW_FULLSCREEN)
            cv2.imshow('selected',a)
            cv2.setMouseCallback('selected',self.closeImage)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    def closeImage(self,event,x,y,flags,param):
        if event == cv2.EVENT_LBUTTONDOWN:
            cv2.destroyAllWindows()
    def ButtonPressAction(self):
        letter=self.sender()
        letter=letter.text()
        if letter != '<-' :
            if letter != 'Enter':
                self.ui.searchLine.setText(self.ui.searchLine.text()+letter)
            else:
                self.searchButtonAction()
                self.keyboard.close()
                self.ui.searchLine.clear()
        else:
            last=self.ui.searchLine.text()
            last=last[:-1]
            self.ui.searchLine.setText(last)
    def keyboardButtonConnect(self):
        self.keyboard.keyBrd.pushButton.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_2.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_3.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_4.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_5.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_6.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_7.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_8.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_9.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_10.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_11.clicked.connect(self.ButtonPressAction)
        self.keyboard.keyBrd.pushButton_12.clicked.connect(self.ButtonPressAction)
    def buttonPressAction(self):
        letter=self.sender()
        self.ui.searchLine.setText(self.ui.searchLine.text()+letter.text())
    def keyboardshowAction(self):
        self.keyboard.show()
        self.keyboard.activateWindow()
        self.keyboard.move(250,50)
    def deletePersonAction(self):
        if not self.ui.allPersonTree.currentItem() == None:
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle('Kişi Sil')
            msg.setText(self.ui.personTable.item(0, 0).text()+' '+self.ui.personTable.item(0, 1).text()+' Adlı Kişiyi Silmek İstediğinize Emin Misiniz?')
            msg.StandardButtons(QtWidgets.QMessageBox.Yes|QtWidgets.QMessageBox.No)
            msg.setIcon(QtWidgets.QMessageBox.Question)
            msg.addButton('Evet', QtWidgets.QMessageBox.YesRole)
            msg.addButton('Hayır', QtWidgets.QMessageBox.NoRole)
            msg.buttonClicked.connect(self.deleteMessageEvent)
            msg.exec_()
        else:
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle('Kişi Sil')
            msg.setText('Lütfen Silmek İstediğiniz Kişiyi Seçin!!!')
            msg.exec_()
    def deleteMessageEvent(self,message):
        if message.text()=='Evet':
            shutil.rmtree(self.patientFolder)
            self.selectPersonButtonAction()
        elif message.text()=='Hayır':
            return
    def deletephotoAction(self):
        if not self.ui.selectedPersonTree.currentItem() == None:
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle('Fotoğraf Sil')
            msg.setText(self.ui.selectedPersonTree.currentItem().text(0)+' Adlı Fotoğrafı Silmek İstediğinize Emin Misiniz?')
            msg.StandardButtons(QtWidgets.QMessageBox.Yes|QtWidgets.QMessageBox.No)
            msg.setIcon(QtWidgets.QMessageBox.Question)
            msg.addButton('Evet', QtWidgets.QMessageBox.YesRole)
            msg.addButton('Hayır', QtWidgets.QMessageBox.NoRole)
            msg.buttonClicked.connect(self.deletephotomessageEvent)
            msg.exec_()
        else:
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle('Fotoğraf Sil')
            msg.setText('Lütfen Silmek Fotoğrafı Seçin!!!')
            msg.exec_()

    def deletephotomessageEvent(self,message):
        if message.text()=='Evet':
            imagepath2 = self.patientFolder + '/' + self.ui.selectedPersonTree.currentItem().text(0)
            os.remove(imagepath2)
            self.personSelectedAction()
        elif message.text()=='Hayır':
            return

    def changePersonEvent(self):
        if self.Panel.editPanel.NameLine.text()=='' or self.Panel.editPanel.SurnameLine.text()=='' or self.Panel.editPanel.TelephoneLine.text()=='':
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle("Uyarı!!")
            msg.setText('Bu Alanlar Boş Bırakılamaz!!!')
            msg.exec_()
            self.Panel.close()
            self.personTableEdit()
        else:
            info = openpyxl.load_workbook(self.patientFolder + '/info.xlsx')
            sheet = info['Sheet1']
            name = sheet.cell(1, 1)
            surname = sheet.cell(1, 2)
            telephone = sheet.cell(1, 3)
            name.value=self.Panel.editPanel.NameLine.text()
            surname.value=self.Panel.editPanel.SurnameLine.text()
            telephone.value=self.Panel.editPanel.TelephoneLine.text()
            info.save(self.patientFolder + '/info.xlsx')
            self.Panel.close()
    def personTableEditKeyboard(self):
        letter = self.sender()
        letter = letter.text()
        if letter=='Enter':
            self.Panel.linePick=self.Panel.linePick+1
            if self.Panel.linePick == 3:
                self.Panel.linePick=0
        if self.Panel.linePick==0:
            self.Panel.editPanel.NameLine.setStyleSheet("background-color:yellow")
            self.Panel.editPanel.TelephoneLine.setStyleSheet("background-color:white")

            if letter != '<-':
                if letter!='Enter':
                    self.Panel.editPanel.NameLine.setText(self.Panel.editPanel.NameLine.text() + letter)
            else:
                last = self.Panel.editPanel.NameLine.text()
                last = last[:-1]
                self.Panel.editPanel.NameLine.setText(last)
        if self.Panel.linePick == 1:
            self.Panel.editPanel.SurnameLine.setStyleSheet("background-color:yellow")
            self.Panel.editPanel.NameLine.setStyleSheet("background-color:white")
            if letter != '<-':
                if letter != 'Enter':
                    self.Panel.editPanel.SurnameLine.setText(self.Panel.editPanel.SurnameLine.text() + letter)
            else:
                last = self.Panel.editPanel.SurnameLine.text()
                last = last[:-1]
                self.Panel.editPanel.SurnameLine.setText(last)
        if self.Panel.linePick == 2:
            self.Panel.editPanel.SurnameLine.setStyleSheet("background-color:white")
            self.Panel.editPanel.TelephoneLine.setStyleSheet("background-color:yellow")
            if letter != '<-':
                if letter != 'Enter':
                    self.Panel.editPanel.TelephoneLine.setText(self.Panel.editPanel.TelephoneLine.text() + letter)
            else:
                last = self.Panel.editPanel.TelephoneLine.text()
                last = last[:-1]
                self.Panel.editPanel.TelephoneLine.setText(last)
    def personTableEdit(self):
        if not self.ui.allPersonTree.currentItem()==None:
            self.Panel=EditPanel()
            self.Panel.setWindowTitle('Kişi Düzenle')
            self.Panel.editPanel.NameLine.setStyleSheet("background-color:yellow")
            self.Panel.editPanel.NameLine.setPlaceholderText(self.ui.personTable.item(0, 0).text())
            self.Panel.editPanel.SurnameLine.setPlaceholderText(self.ui.personTable.item(0, 1).text())
            self.Panel.editPanel.TelephoneLine.setPlaceholderText(self.ui.personTable.item(0, 2).text())
            self.Panel.show()
            self.Panel.editPanel.IDChangeButton.clicked.connect(self.changePersonEvent)
            self.Panel.editPanel.pushButton_2.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_3.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_4.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_5.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_6.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_7.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_8.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_9.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_10.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_11.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_12.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_13.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_14.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_15.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_16.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_17.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_18.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_19.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_20.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_21.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_22.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_23.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_24.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_25.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_26.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_27.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_28.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_29.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_30.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_31.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_32.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_33.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_34.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_35.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_36.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_37.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_38.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_39.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_40.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_41.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_42.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_44.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_45.clicked.connect(self.personTableEditKeyboard)
            self.Panel.editPanel.pushButton_46.clicked.connect(self.personTableEditKeyboard)
        else:
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle("Uyarı!!")
            msg.setText('Lütfen Bilgileri Düzenlenecek Kişiyi Seçiniz!!')
            msg.exec_()
    def searchButtonAction(self):
        self.selectPersonButtonAction()
        item = self.ui.allPersonTree.findItems(self.ui.searchLine.text(), Qt.MatchExactly, 0)
        for i in item:
            i.setSelected(True)
            self.ui.allPersonTree.scrollToItem(i)
        control=self.ui.allPersonTree.selectedItems()
        if control == []:
            m=QtWidgets.QMessageBox()
            m.setWindowTitle('Uyarı!!')
            m.setText('Aradığınız Kullanıcı Kayıtlı Değil!!!')
            m.exec_()
    def analyzeButtonAction(self):
        self.ui.fitzpatrickLabel.setText("")
        self.ui.hairColorLabel.setText("")
        self.ui.freqResultLabel.setText("")
        self.ui.jouleResLabel.setText("")
        if self.ui.selectedPersonTreeRef.currentItem() is None:
            msgImageSel=QtWidgets.QMessageBox()
            msgImageSel.setWindowTitle('Uyarı!!!')
            msgImageSel.setText('Lütfen Görüntü Seçiniz!!!')
            msgImageSel.setIcon(QtWidgets.QMessageBox.Warning)
            msgImageSel.exec_()
            return
        imagePath = self.patientFolder + '/' + self.ui.selectedPersonTreeRef.currentItem().text(0)
        image = cv2.imread(imagePath)
        if image is None:
            return
        image=cv2.resize(image,(640,480),interpolation=cv2.INTER_AREA)
        if self.ui.skinColorButton.isChecked():
            result=imageProcess.skinColorPickProcess(image)
            if result is None:
                self.noSelectionWarning()
                return
            fitz,hair,freq,joule=result
            self.ui.fitzpatrickLabel.setText(fitz)
            self.ui.hairColorLabel.setText(hair)
            self.ui.freqResultLabel.setText(freq)
            self.ui.jouleResLabel.setText(joule)
        elif self.ui.lesionTatooButton.isChecked():
            result=imageProcess.lesionTatooPickProcess(image)
            if result is None:
                self.noSelectionWarning()
                return
            lesrgb,joule,freq=result
            self.ui.fitzpatrickLabel.setText(lesrgb)
            self.ui.freqResultLabel.setText(freq)
            self.ui.jouleResLabel.setText(joule)
        else:
            msg=QtWidgets.QMessageBox()
            msg.setWindowTitle('Uyarı!!!')
            msg.setText('Lütfen İşlem Seçiniz!!!')
            msg.setIcon(QtWidgets.QMessageBox.Warning)
            msg.exec_()
    def noSelectionWarning(self):
        msg=QtWidgets.QMessageBox()
        msg.setWindowTitle('Uyarı!!!')
        msg.setText('Seçilen alanda analiz edilecek piksel bulunamadı!!!')
        msg.setIcon(QtWidgets.QMessageBox.Warning)
        msg.exec_()
    def newPersonKeyboard(self):
        letter = self.sender()
        letter = letter.text()
        if letter=='Enter':
            self.newPersonPanel.linePick=self.newPersonPanel.linePick+1
            if self.newPersonPanel.linePick == 4:
                self.newPersonPanel.linePick=0
        if self.newPersonPanel.linePick==0:
            self.newPersonPanel.newPanel.TelephoneLine.setStyleSheet("background-color:white")
            self.newPersonPanel.newPanel.IDNumberLine.setStyleSheet("background-color:yellow")
            if letter != '<-':
                if letter!='Enter':
                    self.newPersonPanel.newPanel.IDNumberLine.setText(self.newPersonPanel.newPanel.IDNumberLine.text() + letter)
            else:
                last = self.newPersonPanel.newPanel.IDNumberLine.text()
                last = last[:-1]
                self.newPersonPanel.newPanel.IDNumberLine.setText(last)
        if self.newPersonPanel.linePick==1:
            self.newPersonPanel.newPanel.NameLine.setStyleSheet("background-color:yellow")
            self.newPersonPanel.newPanel.IDNumberLine.setStyleSheet("background-color:white")
            if letter != '<-':
                if letter!='Enter':
                    self.newPersonPanel.newPanel.NameLine.setText(self.newPersonPanel.newPanel.NameLine.text() + letter)
            else:
                last = self.newPersonPanel.newPanel.NameLine.text()
                last = last[:-1]
                self.newPersonPanel.newPanel.NameLine.setText(last)
        if self.newPersonPanel.linePick == 2:
            self.newPersonPanel.newPanel.SurnameLine.setStyleSheet("background-color:yellow")
            self.newPersonPanel.newPanel.NameLine.setStyleSheet("background-color:white")
            if letter != '<-':
                if letter != 'Enter':
                    self.newPersonPanel.newPanel.SurnameLine.setText(self.newPersonPanel.newPanel.SurnameLine.text() + letter)
            else:
                last = self.newPersonPanel.newPanel.SurnameLine.text()
                last = last[:-1]
                self.newPersonPanel.newPanel.SurnameLine.setText(last)
        if self.newPersonPanel.linePick == 3:
            self.newPersonPanel.newPanel.TelephoneLine.setStyleSheet("background-color:yellow")
            self.newPersonPanel.newPanel.SurnameLine.setStyleSheet("background-color:white")
            if letter != '<-':
                if letter != 'Enter':
                    self.newPersonPanel.newPanel.TelephoneLine.setText(self.newPersonPanel.newPanel.TelephoneLine.text() + letter)
            else:
                last = self.newPersonPanel.newPanel.TelephoneLine.text()
                last = last[:-1]
                self.newPersonPanel.newPanel.TelephoneLine.setText(last)
    def newPersonButtonAction(self):
        self.newPersonPanel=NewPanel()
        self.newPersonPanel.setWindowTitle('Kişi Ekle')
        self.newPersonPanel.newPanel.IDNumberLine.setStyleSheet("background-color:yellow")
        self.newPersonPanel.show()
        self.newPersonPanel.newPanel.IDNumberButton.clicked.connect(self.IDNumberButtonAction)

        self.newPersonPanel.newPanel.pushButton_2.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_3.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_4.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_5.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_6.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_7.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_8.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_9.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_10.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_11.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_12.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_13.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_14.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_15.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_16.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_17.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_18.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_19.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_20.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_21.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_22.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_23.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_24.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_25.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_26.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_27.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_28.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_29.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_30.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_31.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_32.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_33.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_34.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_35.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_36.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_37.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_38.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_39.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_40.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_41.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_42.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_44.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_45.clicked.connect(self.newPersonKeyboard)
        self.newPersonPanel.newPanel.pushButton_46.clicked.connect(self.newPersonKeyboard)
    def IDNumberButtonAction(self):
        IDNumber = self.newPersonPanel.newPanel.IDNumberLine.text()
        if len(IDNumber) == 11 and IDNumber.isnumeric():
            if not os.path.isdir(self.path+"/"+IDNumber):
                if (self.newPersonPanel.newPanel.NameLine.text()) == '' or (self.newPersonPanel.newPanel.SurnameLine.text()) == '' or (self.newPersonPanel.newPanel.TelephoneLine.text())=='':
                    a = QtWidgets.QMessageBox()
                    a.setText('Lütfen Eksik Bilgi Bırakmayınız')
                    a.exec_()
                    return
                else:
                    os.mkdir(self.path+"/"+IDNumber)
                    self.newPersonPanel.close()
                    workbook = xlsxwriter.Workbook(self.path+'/'+IDNumber+'/'+'info.xlsx')
                    worksheet=workbook.add_worksheet()
                    worksheet.write(0, 0, self.newPersonPanel.newPanel.NameLine.text())
                    worksheet.write(0,1,self.newPersonPanel.newPanel.SurnameLine.text())
                    worksheet.write(0,2,self.newPersonPanel.newPanel.TelephoneLine.text())
                    workbook.close()
            else:
                x=QtWidgets.QMessageBox()
                x.setText('Bu Hasta Kayıtlı!!!!')
                item=self.ui.allPersonTree.findItems(IDNumber,Qt.MatchExactly,0)
                for i in item:
                    i.setSelected(True)
                    self.ui.allPersonTree.scrollToItem(i)
                x.exec_()
        else:
            m=QtWidgets.QMessageBox()
            m.setWindowTitle("Uyarı!!")
            m.setText('Hatalı Kimlik Numarası Girdiniz Lütfen Kontrol ediniz!!!')
            m.exec_()
        self.selectPersonButtonAction()
    def takePhotoButtonAction(self):
        if self.videoImage is None:
            return  # camera not started yet
        self.takenImage=self.videoImage
        self.timerCamera.stop()
        self.msg=QtWidgets.QMessageBox()
        self.msg.setWindowTitle('Görüntü Seçimi')
        self.msg.setText('Bu Görüntüyü Kullanmak İstediğinize Emin Misiniz?')
        self.msg.setIcon(QtWidgets.QMessageBox.Question)
        self.msg.addButton('Evet',QtWidgets.QMessageBox.YesRole)
        self.msg.addButton('Hayır', QtWidgets.QMessageBox.NoRole)
        self.msg.buttonClicked.connect(self.messageEvent)
        self.msg.activateWindow()
        self.msg.exec_()
    #def takeProfilePhotoButtonAction(self):
    #    self.takenImage=self.videoImage
    #    self.timerCamera.stop()
    #    msg=QtWidgets.QMessageBox()
    #    msg.setWindowTitle('Görüntü Seçimi')
    #    msg.setText('Profil Fotoğrafını Kullanmak İstediğinize Emin Misiniz?')
    #    msg.setIcon(QtWidgets.QMessageBox.Question)
    #    msg.addButton('Evet',QtWidgets.QMessageBox.YesRole)
    #    msg.addButton('Hayır', QtWidgets.QMessageBox.NoRole)
    #    msg.buttonClicked.connect(self.profileMessageEvent)
    #    msg.exec_()
    #def profileMessageEvent(self,message):
    #    print(message.text())
    #    if message.text() == 'Evet':
    #        cv2.destroyAllWindows()
    #        profilePic=self.takenImage
    #        cv2.imwrite(self.patientFolder+'/profile.jpg',profilePic)
    #        self.personSelectedAction()
    #        cv2.destroyAllWindows()
    #        self.closeCameraAction
    #    if message.text() == 'Hayır':
    #        cv2.destroyAllWindows()
    def messageEvent(self,message):
        if message.text() == 'Evet':
            cv2.destroyAllWindows()
            self.msg.close()
            del self.msg
            userDate=date.today()
            userTime=datetime.now()
            day=userDate
            time=userTime.strftime('(%H-%M)')
            day=day.strftime("(%d-%m-%Y)")
            day=str(day)
            name="/"+day+time+".jpg"
            self.finalImage = self.takenImage
            cv2.imwrite(self.patientFolder+name,self.finalImage)
            cv2.destroyAllWindows()
            self.personSelectedAction()
            self.closeCameraAction()
        if message.text() == 'Hayır':
            cv2.destroyAllWindows()
            self.timerCamera.start(10)
    def closeCameraAction(self):
        if self.timerCamera.isActive():
            self.timerCamera.stop()
    def startCameraAction(self):
            self.timerCamera.start(10)
    def openCameraAction(self):
        # kamera açılması
        if self.ui.tabWidget.isTabEnabled(1):
            self.timerCamera.start(10)
    def getImageFromCamera(self):
        #picamera ile görüntü alma
        ok, frame = self.capture.read()
        if not ok:
            return
        self.videoImage = frame
        self.setPixImage(self.videoImage, self.ui.cameraPhotoLabel)
        if self.ui.allPersonTree.selectedItems() == None:
            self.closeCameraAction()
    def personSelectedAction(self):
        empty = cv2.imread('empty.png')
        self.setPixImage(empty, self.ui.photo)
        self.ui.selectedPersonTree.clear()
        self.ui.selectedPersonTreeRef.clear()
        item=self.ui.allPersonTree.currentItem()
        self.patientFolder=self.selectedFolder+'/'+item.text(0)
        self.patientImages=os.listdir(self.patientFolder)
        #imagePath = (self.patientFolder + '/' + 'profile.jpg')
        #if not os.path.isfile(imagePath):
        #    imagePath ='blank.jpg'
        #image = cv2.imread(imagePath)
        #dim=(self.ui.personPhoto.size().width(),self.ui.personPhoto.size().height())
        #cv2.resize(image,dim,interpolation=cv2.INTER_LINEAR)
        #self.setPixImage(image,self.ui.personPhoto)
        for i in range(len(self.patientImages)):
            if '.jpg' in self.patientImages[i-1] :
                personImage=QTreeWidgetItem(self.ui.selectedPersonTree,[self.patientImages[i-1]])
                personImage.setIcon(0,QIcon('jpg.ico'))
                personImage=QTreeWidgetItem(self.ui.selectedPersonTreeRef, [self.patientImages[i - 1]])
                personImage.setIcon(0,QIcon('jpg.ico'))
        infoPath=self.patientFolder+'/info.xlsx'
        if os.path.isfile(infoPath):
            a=pd.read_excel(infoPath)
            info=[]
            for data in a:
                info.append(data)
            self.ui.personTable.setItem(0,0, QtWidgets.QTableWidgetItem((info[0])))
            self.ui.personTable.setItem(0,1, QtWidgets.QTableWidgetItem((info[1])))
            self.ui.personTable.setItem(0,2, QtWidgets.QTableWidgetItem((info[2])))
        else:
            self.ui.personTable.setItem(0, 0, QtWidgets.QTableWidgetItem(('')))
            self.ui.personTable.setItem(0, 1, QtWidgets.QTableWidgetItem(('')))
            self.ui.personTable.setItem(0, 2, QtWidgets.QTableWidgetItem(('')))
    def imageProcessTreeAction(self):
        item=self.ui.selectedPersonTreeRef.currentItem()
        imagePath=(self.patientFolder+'/'+item.text(0))
        image=cv2.imread(imagePath)
        image=cv2.resize(image,(640,480),interpolation=cv2.INTER_AREA)
        self.setPixImage(image,self.ui.imageProcessPhoto)
    def selectedPersonAction(self):
        item=self.ui.selectedPersonTree.currentItem()
        imagePath=(self.patientFolder+'/'+item.text(0))
        image=cv2.imread(imagePath)
        image=cv2.resize(image,(640,480),interpolation=cv2.INTER_AREA)
        self.setPixImage(image,self.ui.photo)
    def setPixImage(self,image,obj):
        if image is None:
            return
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        h, w, ch = image.shape
        bytes_per_line = ch * w
        convert_to_Qt_format = QtGui.QImage(image.data, w, h, bytes_per_line, QtGui.QImage.Format_RGB888)
        last_image = QtGui.QPixmap.fromImage(convert_to_Qt_format)
        last_image = last_image.scaled(obj.size().width(), obj.size().height(), Qt.KeepAspectRatioByExpanding)
        obj.setPixmap(last_image)
    def tablock(self):
        self.selectedPerson=self.ui.allPersonTree.currentItem()
        if self.selectedPerson==None:
            self.ui.tabWidget.setTabEnabled(1,False)
            self.ui.tabWidget.setTabEnabled(2,False)
        if self.selectedPerson!=None:
            self.ui.tabWidget.setTabEnabled(1,True)
            self.ui.tabWidget.setTabEnabled(2, True)
            self.timer.stop()
    def selectPersonButtonAction(self):
        if self.selectedFolder != '':
            self.ui.allPersonTree.clear()
            self.ui.selectedPersonTree.clear()
            self.selectedFolder=[]
            self.folders=[]
        self.path=os.path.join(BASE_DIR,"Hastalar")
        if not (os.path.isdir(self.path)):
            os.mkdir(self.path)
        self.selectedFolder = self.path
        self.folders=os.listdir(self.selectedFolder)
        self.folders.sort()
        for i in range(len(self.folders)):
            if self.folders[i-1].find('.')==-1:
                persons=QTreeWidgetItem(self.ui.allPersonTree,[self.folders[i-1]])
                persons.setIcon(0,QIcon('foldericon.ico'))
        self.ui.allPersonTree.sortItems(0,QtCore.Qt.AscendingOrder)
        control=self.ui.allPersonTree.currentItem()
        if control == None:
            self.timerListUpdate.stop()
        else:
            self.timerListUpdate.start(1000)
        if self.ui.allPersonTree.currentItem()==None:
            self.timer.start(1000)
def RunApp():
    os.chdir(BASE_DIR)  # icons and images are loaded with relative paths
    app = QtWidgets.QApplication(sys.argv)
    window = myGUI()
    window.show()
    sys.exit(app.exec_())
if __name__ == '__main__':
    RunApp()