import cv2 as cv
from numpy import asarray
area_threshold=300
debug = 1


masks_values= [[(105,46,132), (125,239,219)], 
           [(110,86,132), (125,239,219)], 
            [(111,116,132), (125,239,219)],]
             
             
 
# Load the image
image= cv.imread("1.png")




image= asarray(image)

hsv = cv.cvtColor(image, cv.COLOR_BGR2HSV)
image_height, image_width, channels = image.shape
if (debug==1): print("image width and heigth", image_width, image_height )
    
masks=[]
for mask_values in masks_values:
    mask = cv.inRange(hsv,mask_values[0] , mask_values[1])
    masks.append(mask)

final_mask = masks[0]
for mask in masks[1:]:
    final_mask = cv.bitwise_or(final_mask, mask)
if (debug==1): 
    thresholded  = cv.bitwise_and(image,image, mask=final_mask)  #pour debug
    cv.imshow('thr', thresholded)

# Find connected components in the thresholded image
output = cv.connectedComponentsWithStats(final_mask, connectivity=8)
num_labels = output[0]
stats = output[2]
effector_position=[]
# Loop over each connected component and draw a rectangle around it
for i in range(1, num_labels):
    area = stats[i, cv.CC_STAT_AREA]
    if area > area_threshold:
        centroid_x = stats[i, cv.CC_STAT_LEFT] + int(stats[i, cv.CC_STAT_WIDTH] / 2)
        centroid_y = stats[i, cv.CC_STAT_TOP] + int(stats[i, cv.CC_STAT_HEIGHT] / 2)

        effector_position.append([area, centroid_x, centroid_y])
        
        if (debug==1): 
            #ce bloc est a enlever apres, il sert juste pour entourer les zones detectées pour mieux les voir
            x = stats[i, cv.CC_STAT_LEFT]
            y = stats[i, cv.CC_STAT_TOP]
            width = stats[i, cv.CC_STAT_WIDTH]
            height = stats[i, cv.CC_STAT_HEIGHT]
            #print(f"Found a connected component with area {area} at centroid ({centroid_x}, {centroid_y})")
            cv.rectangle(image, (x, y), (x + width, y + height), (0, 0, 255), 2)
        
# Display the output image with rectangles drawn around the connected components
effector_position = sorted(effector_position, key=lambda x: x[0], reverse=True)
if (debug==1): 
    print (effector_position)
    cv.imshow('Output', image)
    cv.waitKey(0)
    cv.destroyAllWindows()

print("La position de l'effecteur dans l'image est:   x= ",effector_position[0][1], 
          " , y= ", effector_position[0][2] )




#masks_values= [[(0,40,110), (4,54,132)], 
#            [(30,205,167), (30,205,167)], 
#            [(29,73,191), (29,74,191)], 
#            [(29,43,194), (29,43,194)], 
#            [(29,48,192), (29,48,192)] ]  