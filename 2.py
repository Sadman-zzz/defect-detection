

# get total contours
num_of_con = str(len(contours) - 1)
print("Number of Contours found = " + num_of_con)
if len(contours) > 1:
    print('======================================')
    print('=       MARKINGS DETECTED            =')
    print('======================================\n\n')

# show original img
#cv2.imshow('Original Image', imageOri)
# draw contours on original img
if int(num_of_con) != 0:
    for i in range(int(num_of_con)):
        highlighted_img = cv2.drawContours(imageOri, contours, i, CON_COLOR, CON_THICKNESS)

    highlighted_img = cv2.putText(highlighted_img, 'Approximately {} defect(s) detected'.
                                  format(num_of_con), (5, 15),
                                  font, 0.5, GREEN, 1, cv2.LINE_AA)
else:
    highlighted_img = cv2.putText(imageOri, 'Unable to detect defects!',
                                  (5, 15), font, 0.5, RED, 2, cv2.LINE_AA)

# show markings highlighted img
cv2.imshow('Highlighted Defect', highlighted_img)
# save image containing highlighted defect
cv2.imwrite('Output Images/{}_DEFECTS_HIGHLIGHTED.jpg'.format(file.split('.')[0]), highlighted_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

