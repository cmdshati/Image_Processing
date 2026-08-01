import cv2 
import numpy as np

img = cv2.imread("image.jpg",0)

if img is None:
    print("Image is not found")
    exit()


F = np.fft.fft2(img)

F_shift = np.fft.fftshift(F)

h,w= img.shape

cx = h//2
cy = w//2

D0 = 20 

H = np.zeros((h,w), dtype = np.uint8)

for u in range(h):
    for v in range(w):
        D = ((u-cx)**2 + (v-cy)**2)**0.5

        if(D<=D0):
            H[u][v]= 1
        else:
            H[u][v] =0 

G = H * F_shift

G_shift = np.fft.ifftshift(G)

img_back = np.fft.ifft2(G_shift)

img_back = np.abs(img_back)

img_back  = np.uint8 (img_back)

# Save result 

cv2.imwrite("Mask image.jpg ",H*255)
cv2.imwrite ("Lowpass_Output.jpg", img_back)
print("Done")





