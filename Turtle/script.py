# Name : Timothy Nakev
# Project Name : Turtle Project
# Date : 9/15/2025














# NOTE: SOME IMAGES MAY TAKE LONGER THAN OTHERS, EXPECT A WAIT TIME FOR SOME IMAGES. IF YOU DON'T WANT TO WAIT, TRY SWITCHING IMAGES AND COMING BACK LATER.

# CHECK config.py FOR CONFIGURATIONS

from turtle import Turtle, Screen
from PIL import Image, ImageFilter
from config import IMAGE_FILES, IMAGE_CHOICE, INSTANT_DRAW, TURTLE_VISIBLE, GRAY_SHADES

t = Turtle()
t.speed(0)
t.penup()

# fetch image file from config
image_filename = IMAGE_FILES.get(IMAGE_CHOICE)

# try finding image file
try:
    chosen_image = Image.open(image_filename)
except FileNotFoundError:
    print(f"File {image_filename} not found.")
    exit()

# set instant drawing on/off based on configs
if INSTANT_DRAW:
    Screen().tracer(0)
else:
    Screen().tracer(1)

# set turtle visibility based on configs
if not TURTLE_VISIBLE:
    t.hideturtle()

chosen_image.resize((200, 200))
image = chosen_image.convert('L')

pixels = image.load()

width, height = image.size
xOff = -width // 2
yOff = height // 2

for y in range(height):
    for x in range(width):
        grayscale_value = pixels[x, y]

        if grayscale_value > 220:
            t.color(GRAY_SHADES["shade1"])
        elif grayscale_value > 170:
            t.color(GRAY_SHADES["shade2"])
        elif grayscale_value > 120:
            t.color(GRAY_SHADES["shade3"])
        elif grayscale_value > 70:
            t.color(GRAY_SHADES["shade4"])
        else:  # grayscale_value <= 70
            t.color(GRAY_SHADES["shade5"])

        t.goto(x + xOff, yOff - y)
        t.dot(3)

Screen().tracer(1)
t.hideturtle()
Screen().mainloop()

'''
LLMs should be used to complete creative programs in class because they include lots of tools and tricks that can be utilized for learning.
Some of these include things like suggestions, auto-complete, better file management and more.
I personally have learned lots of things because of suggestions on things like functions to use or operations.
'''