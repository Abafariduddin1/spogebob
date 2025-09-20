import cv2
import numpy
import sys

spongebob = cv2.imread("L.9/spongebob.jpg")
field1 = cv2.imread("L.9/field.jpg")
field = cv2.resize(field1,(640,480))


spongebobhsv = cv2.cvtColor(spongebob,cv2.COLOR_BGR2HSV)
lowergreen = numpy.array([40, 40, 40])
highergreen = numpy.array([80, 255, 255])
mask1 = cv2.inRange(spongebobhsv,lowergreen,highergreen)
notmask = cv2.bitwise_not(mask1)
combining = cv2.bitwise_and(spongebob,spongebob,mask=notmask)
comb2 = cv2.bitwise_and(field, field, mask=mask1)
final = cv2.addWeighted(comb2,1,combining,1,0)


cv2.imshow("screen",final)
if cv2.waitKey(0) == 113:
    sys.exit()
