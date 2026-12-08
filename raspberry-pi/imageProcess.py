import cv2
import numpy as np

drawing = False
segmentedImage = None
segmentedImageINV = None


def meanRGB(img):
    """Mean [R, G, B] of the non-black pixels of a BGR image, or None if there are none.

    The pixel values are converted to float before averaging. (The earlier code summed
    uint8 values with Python's sum(), which wraps around at 256 and gave wrong means.)
    """
    mask = img.any(axis=2)
    if not mask.any():
        return None
    b, g, r = img[mask].astype(np.float64).mean(axis=0)
    return [round(r), round(g), round(b)]


def regionBorderSelect(event, x, y, flags, img):
    global ix, iy, drawing, mode, lastImage, firstyPoint, firstxPoint
    lastImage = img
    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y
        firstxPoint = x
        firstyPoint = y
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing == True:
            cv2.line(img, (ix, iy), (x, y), (255, 0, 0), 2)
            ix = x
            iy = y
            cv2.namedWindow("Alan Secimi", cv2.WND_PROP_FULLSCREEN)
            cv2.setWindowProperty("Alan Secimi", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
            cv2.imshow('Alan Secimi', img)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.line(img, (firstxPoint, firstyPoint), (x, y), (255, 0, 0), 2)
        cv2.namedWindow("Alan Secimi", cv2.WND_PROP_FULLSCREEN)
        cv2.setWindowProperty("Alan Secimi", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
        cv2.imshow('Alan Secimi', img)
        lastImage = img
        cv2.destroyAllWindows()



def fitzpatrick(skinRGB):

    fitz1_rgb = np.array([255, 225, 200]);
    fitz2_rgb = np.array([240, 220, 175]);
    fitz3_rgb = np.array([225, 180, 150]);
    fitz4_rgb = np.array([180, 140, 100]);
    fitz5_rgb = np.array([150, 80, 50]);
    fitz6_rgb = np.array([100, 60, 40]);
    skinRGB = np.array(skinRGB)
    fit1_res = np.linalg.norm(skinRGB - fitz1_rgb);
    fit2_res = np.linalg.norm(skinRGB - fitz2_rgb);
    fit3_res = np.linalg.norm(skinRGB - fitz3_rgb);
    fit4_res = np.linalg.norm(skinRGB - fitz4_rgb);
    fit5_res = np.linalg.norm(skinRGB - fitz5_rgb);
    fit6_res = np.linalg.norm(skinRGB - fitz6_rgb);
    result = [fit1_res, fit2_res, fit3_res, fit4_res, fit5_res, fit6_res];
    decision = min(result);
    if decision == fit1_res:
        fitzpatrickLabel = '1'
    elif decision == fit2_res:
        fitzpatrickLabel = '2'
    elif decision == fit3_res:
        fitzpatrickLabel = '3'
    elif decision == fit4_res:
        fitzpatrickLabel = '4'
    elif decision == fit5_res:
        fitzpatrickLabel = '5'
    elif decision == fit6_res:
        fitzpatrickLabel = '6'

    return fitzpatrickLabel
def calculateJoule(fitzResult='', hairResult='',lescolorlabel=''):
    if fitzResult == "1" and hairResult=="Açık":
        jouleresult = "600"
    elif fitzResult == "1" and hairResult=="Orta":
        jouleresult = "620"
    elif fitzResult == "1" and hairResult == "Koyu":
        jouleresult = "630"
    elif fitzResult == "2" and hairResult=="Açık":
        jouleresult = "650"
    elif fitzResult == "2" and hairResult == "Orta":
        jouleresult = "680"
    elif fitzResult == "2" and hairResult == "Koyu":
        jouleresult = "700"
    elif fitzResult == "3" and hairResult=="Açık":
        jouleresult = "720"
    elif fitzResult == "3" and hairResult == "Orta":
        jouleresult = "750"
    elif fitzResult == "3" and hairResult == "Koyu":
        jouleresult = "780"
    elif fitzResult == "4" and hairResult=="Açık":
        jouleresult = "800"
    elif fitzResult == "4" and hairResult == "Orta":
        jouleresult = "820"
    elif fitzResult == "4" and hairResult == "Koyu":
        jouleresult = "840"
    elif fitzResult == "5" and hairResult=="Açık":
        jouleresult = "860"
    elif fitzResult == "5" and hairResult == "Orta":
        jouleresult = "900"
    elif fitzResult == "5" and hairResult == "Koyu":
        jouleresult = "950"
    elif fitzResult == "6" and hairResult=="Açık":
        jouleresult = "960"
    elif fitzResult == "6" and hairResult == "Orta":
        jouleresult = "980"
    elif fitzResult == "6" and hairResult == "Koyu":
        jouleresult = "1000"
    elif lescolorlabel=="Çok Açık Ben":
        jouleresult="1"
    elif lescolorlabel=="Açık Ben":
        jouleresult="2"
    elif lescolorlabel=="Orta Ben":
        jouleresult="3"
    elif lescolorlabel=="Koyu Ben":
        jouleresult="4"
    elif lescolorlabel=="Çok Koyu Ben":
        jouleresult="5"


    return jouleresult
def calculateFreq(fitzResult='',hairResult='',lescolorlabel=''):
    if fitzResult == "1" and hairResult=="Açık":
        freqresult = "1"
    elif fitzResult == "1" and hairResult=="Orta":
        freqresult = "1"
    elif fitzResult == "1" and hairResult == "Koyu":
        freqresult = "1"
    elif fitzResult == "2" and hairResult=="Açık":
        freqresult = "2"
    elif fitzResult == "2" and hairResult == "Orta":
        freqresult = "2"
    elif fitzResult == "2" and hairResult == "Koyu":
        freqresult = "2"
    elif fitzResult == "3" and hairResult=="Açık":
        freqresult = "3"
    elif fitzResult == "3" and hairResult == "Orta":
        freqresult = "3"
    elif fitzResult == "3" and hairResult == "Koyu":
        freqresult = "4"
    elif fitzResult == "4" and hairResult=="Açık":
        freqresult = "4"
    elif fitzResult == "4" and hairResult == "Orta":
        freqresult = "5"
    elif fitzResult == "4" and hairResult == "Koyu":
        freqresult = "6"
    elif fitzResult == "5" and hairResult=="Açık":
        freqresult = "6"
    elif fitzResult == "5" and hairResult == "Orta":
        freqresult = "7"
    elif fitzResult == "5" and hairResult == "Koyu":
        freqresult = "8"
    elif fitzResult == "6" and hairResult=="Açık":
        freqresult = "8"
    elif fitzResult == "6" and hairResult == "Orta":
        freqresult = "9"
    elif fitzResult == "6" and hairResult == "Koyu":
        freqresult = "10"
    elif lescolorlabel=="Çok Açık Ben":
        freqresult="1"
    elif lescolorlabel=="Açık Ben":
        freqresult="2"
    elif lescolorlabel=="Orta Ben":
        freqresult="3"
    elif lescolorlabel=="Koyu Ben":
        freqresult="4"
    elif lescolorlabel=="Çok Koyu Ben":
        freqresult="5"

    return freqresult
def lesionColor(lesresult):
    if lesresult == '1':
        lescolorlabel = 'Çok Açık Ben'
    elif lesresult == '2':
        lescolorlabel = 'Açık Ben'
    elif lesresult == '3':
        lescolorlabel = 'Orta Ben'
    elif lesresult == '4':
        lescolorlabel = 'Koyu Ben'
    elif lesresult == '5':
        lescolorlabel = 'Çok Koyu Ben'
    elif lesresult == '6':
        lescolorlabel = 'Çok Koyu Ben'
    return lescolorlabel

def hairColor(hairRGB):
    hair1_rgb = np.array([255, 255, 255]);
    hair2_rgb = np.array([120, 120, 120]);
    hair3_rgb = np.array([0, 0, 0]);

    hairRGB = np.array(hairRGB)
    hair1_res = np.linalg.norm(hairRGB - hair1_rgb);
    hair2_res = np.linalg.norm(hairRGB - hair2_rgb);
    hair3_res = np.linalg.norm(hairRGB - hair3_rgb);

    result = [hair1_res, hair2_res, hair3_res];
    decision = min(result);
    if decision == hair1_res:
        hairColorLabel = 'Açık'
    elif decision == hair2_res:
        hairColorLabel = 'Orta'
    elif decision == hair3_res:
        hairColorLabel = 'Koyu'

    return hairColorLabel

def getThresh(value):
    global segmentedImage,segmentedImageINV
    a=cv2.cvtColor(colordumbp,cv2.COLOR_BGR2GRAY)
    a=cv2.equalizeHist(a)
    th,segmentedImage=cv2.threshold(a,value,255,cv2.THRESH_BINARY)
    segmentedImageINV=cv2.bitwise_not(segmentedImage)
    segmentedImage=cv2.bitwise_and(colordumbp,colordumbp,mask=segmentedImage)
    segmentedImageINV = cv2.bitwise_and(colordumbp, colordumbp, mask=segmentedImageINV)
    cv2.namedWindow("segmentedINV",cv2.WND_PROP_FULLSCREEN)
    cv2.imshow("segmented",segmentedImage)
    cv2.resizeWindow("segmented",400,500)
    cv2.imshow("segmentedINV",segmentedImageINV)
    cv2.resizeWindow("segmentedINV",400,500)

def closeImage(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.destroyAllWindows()

def skinColorPickProcess(image):
    image = cv2.resize(image, (640, 480), interpolation=cv2.INTER_AREA)
    lastImage = image
    h, w, ch = image.shape
    cv2.namedWindow("Alan Secimi", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("Alan Secimi", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.setMouseCallback('Alan Secimi', regionBorderSelect, param=image)
    cv2.imshow('Alan Secimi', image)
    cv2.waitKey(0)
    seg = cv2.inRange(lastImage, (254, 0, 0), (255, 0, 0))
    mask = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(seg, mask, (0, 0), 255);
    seg = cv2.bitwise_not(seg)
    cv2.destroyAllWindows()
    segFinal = cv2.bitwise_and(image, image, mask=seg)
    cv2.namedWindow("segmented", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("segmented", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.imshow('segmented', segFinal)
    cv2.setMouseCallback('segmented', closeImage)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    a = np.nonzero(segFinal)
    if len(a[0]) == 0:
        return
    row = a[0]
    col = a[1]
    global colordumbp
    colordumbp = segFinal[min(row):max(row) + 1, min(col):max(col) + 1]
    cv2.destroyAllWindows()
    cv2.namedWindow("segmented", cv2.WND_PROP_FULLSCREEN)
    cv2.imshow('segmented', colordumbp)
    cv2.createTrackbar('Esik', 'segmented', 127, 255, getThresh)
    getThresh(127)  # the callback only runs when the slider moves; set an initial split
    cv2.setMouseCallback('segmented', closeImage)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    ##segmented skin area
    skinRGB = meanRGB(segmentedImage)
    if skinRGB is None:
        return
    fitzResult = fitzpatrick(skinRGB)
    ##segmented hair area
    hairRGB = meanRGB(segmentedImageINV)
    if hairRGB is None:
        return
    hairResult=hairColor(hairRGB)

    freqresult=calculateFreq(fitzResult,hairResult,'')
    jouleresult=calculateJoule(fitzResult,hairResult,'')
    return fitzResult, hairResult, freqresult, jouleresult


def lesionTatooPickProcess(image):
    image=cv2.resize(image,(640,480),interpolation=cv2.INTER_AREA)
    lastImage = image
    h, w, ch = image.shape
    cv2.namedWindow("Alan Secimi", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("Alan Secimi", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.setMouseCallback('Alan Secimi', regionBorderSelect, param=image)
    cv2.imshow('Alan Secimi', image)
    cv2.waitKey(0)
    seg = cv2.inRange(lastImage, (254, 0, 0), (255, 0, 0))
    mask = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(seg, mask, (0, 0), 255);
    seg = cv2.bitwise_not(seg)
    cv2.destroyAllWindows()
    segFinal = cv2.bitwise_and(image, image, mask=seg)
    cv2.namedWindow("segmented", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("segmented", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.imshow('segmented', segFinal)
    cv2.setMouseCallback('segmented', closeImage)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    a = np.nonzero(segFinal)
    if len(a[0]) == 0:
        return
    row = a[0]
    col = a[1]
    colordumbp = segFinal[min(row):max(row) + 1, min(col):max(col) + 1]
    dumb = segFinal[min(row):max(row) + 1, min(col):max(col) + 1]
    dumb = cv2.cvtColor(dumb, cv2.COLOR_BGR2GRAY)
    ret, dumb = cv2.threshold(dumb, 10, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    dumb = cv2.bitwise_and(colordumbp, colordumbp, mask=dumb)

    cv2.destroyAllWindows()
    cv2.namedWindow("segmented", cv2.WND_PROP_FULLSCREEN)
    cv2.setWindowProperty("segmented", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.imshow('segmented', dumb)
    cv2.setMouseCallback('segmented', closeImage)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    lesRGB = meanRGB(dumb)
    if lesRGB is None:
        return
    lesresult = fitzpatrick(lesRGB)
    lescolorlabel=lesionColor(lesresult)
    jouleresult=calculateJoule('','',lescolorlabel)
    freqresult = calculateFreq('', '', lescolorlabel)
    return lescolorlabel,jouleresult,freqresult


