"""
This example demonstrates how to use NumPy to do image transition.
"""
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def image_load(filename):
  img = plt.imread(filename)
  if img.dtype == np.uint8:
      return img
  else:
      img *= 255
      return img.astype(np.uint8)

#Question 3
#Part A
def convert_bw(img):
    r = img[:, :, 0].astype(np.uint16)
    g = img[:, :, 1].astype(np.uint16)
    b = img[:, :, 2].astype(np.uint16)
    avg = (r+g+b) / 3
    bw = avg[:, :, np.newaxis]
    bw = np.broadcast_to(bw, (img.shape[0], img.shape[1], img.shape[2]))
    bw = bw.astype(np.uint8)
    return bw

#Part B
def image_gen(file1, steps=30):
    """Generator for image arrays."""
    img1 = image_load(file1)
    img2 = convert_bw(img1)     # load the two image files into ndarrays
     
    # go from img1 to img2 than back to img1. s varies from 0 to 1 and then back to 0:
    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # construct now the list of images, so that we don't have to repeat that later:
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]    

    # get a  new image as a combination of img1 and img2
    while True:             # repeat all images in a loop
        for img in images:
           yield img 
            
fig = plt.figure()
# create image plot and indicate this is animated. Start with an image.
im = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation='none')

# the two images must have the same shape:
imggen = image_gen("florida-keys-800-480.jpg", steps=30)

# updatefig is called for each frame, each update interval:
def updatefig(*args):
    global imggen
    img_array = next(imggen)     # get next image animation frame
    im.set_array(img_array)       # set it. FuncAnimation will display it
    return (im,)

# create animation object that will call function updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False)
plt.title("Image transformation")
plt.show()
