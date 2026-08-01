#ID : 21701034
import cv2
import numpy as np

# Read grayscale image
img = cv2.imread("image.jpg", 0)

if img is None:
    print("Image not found")
    exit()


# DFT (Discrete Fourier Transform)


# 2D Fourier Transform
F = np.fft.fft2(img)

# Shift low frequency to center
F_shift = np.fft.fftshift(F)


# Create Ideal Low Pass Filter


h, w = img.shape

# center point
cx = w // 2
cy = h // 2

# cutoff frequency
D0 = 30

# create mask
H = np.zeros((h, w), dtype=np.uint8)

for u in range(h):
    for v in range(w):

        # distance from center
        D = ((u - cy)**2 + (v - cx)**2) ** 0.5

        # Ideal Low Pass Filter
        if D <= D0:
            H[u][v] = 1
        else:
            H[u][v] = 0



G = H * F_shift
#  Apply Filter


# save mask image

cv2.imwrite("mask.jpg", H * 255)


# shift back
G_shift = np.fft.ifftshift(G)

# inverse transform
img_back = np.fft.ifft2(G_shift)

# magnitude
img_back = np.abs(img_back)

# convert to image
img_back = np.uint8(img_back)


# Save Output


cv2.imwrite("lowpass_output.jpg", img_back)

print("Done")