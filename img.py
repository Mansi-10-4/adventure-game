import matplotlib.pyplot as plt
import matplotlib.image as png

# Read the image
img = png.imread('C:\\Users\\Mansi Patel\\mansi-python\\car.jpg')

# Display the image
plt.imshow(img)
plt.axis('off')  # Hide axes
plt.show()