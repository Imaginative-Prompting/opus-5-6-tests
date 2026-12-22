import cv2, numpy as np
im=cv2.imread("tests/study.png")
a=cv2.resize(im[:1050,:1600],(1160,760))
b=cv2.imread('tests/4.png')[:690,:580];c=cv2.resize(cv2.flip(cv2.imread('tests/3.png'),1),(580,705))
cv2.imwrite('tests/look.jpg',np.vstack((a,np.hstack((b,c[:690])))))
