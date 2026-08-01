import cv2
import numpy as np

A = cv2.imread("rose.jpg",0)
B = cv2.imread("cameraman.jpg",0)

if A is None  or B is None:
    print("image is not found")
    exit()


if(A.shape == B.shape):
    print("Image size are same")
else:
    print("Image size are not same")
    exit()    

# create two output image  
h,w = A.shape

linear = np.zeros((h,w), dtype= np.uint8)
non_linear = np.zeros((h,w),dtype = np.uint8)



for i in range(h):
     for j in range(w):
         a = int(A[i][j])
         b = int(B[i][j])
        #  linear operation
         linear[i][j] = (0.5 *a + 0.5 *b)
        #  non-linear operation
         non_linear[i][j] = abs(a-b)


# Save output images
cv2.imwrite("Original_Rose.jpg", A)
cv2.imwrite("Original_Cameraman.jpg",B)
cv2.imwrite("Linear_Output.jpg", linear)
cv2.imwrite("Non_linear_Output.jpg", non_linear)
print("Done")






         

