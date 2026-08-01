#ID : 21701034
import cv2
import numpy as np

# Read two grayscale images
A = cv2.imread("cameraman.jpg", 0)
B = cv2.imread("rose.jpg", 0)

# Check image loaded or not
if A is None or B is None:
    print("Image not found")
    exit()

# Check same size
if A.shape != B.shape:
    print("Images size not same")
    exit()

# Image size
h, w = A.shape

# Create output images
linear = np.zeros((h,w), dtype= np.uint8)
non_linear = np.zeros((h,w),dtype = np.uint8)

# linear = [[0 for j in range(w)] for i in range(h)]
# nonlinear = [[0 for j in range(w)] for i in range(h)]


# Processing

for i in range(h):
    for j in range(w):

        a = int(A[i][j])
        b = int(B[i][j])

        # Linear operation
        linear[i][j] = (0.5 * a + 0.5 * b)

        # Nonlinear operation
        non_linear[i][j] = abs(a - b)

# Convert list to image
# linear = np.array(linear, dtype=np.uint8)
# nonlinear = np.array(non_linear, dtype=np.uint8)

# Save outputs
cv2.imwrite("Original_Cameraman.jpg", A)
cv2.imwrite("Original_Rose.jpg", B)
cv2.imwrite("Linear_Output.jpg", linear)
cv2.imwrite("Nonlinear_Output.jpg", non_linear)



print("Done")

