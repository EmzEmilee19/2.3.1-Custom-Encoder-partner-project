import tkinter as tk
import turtle as trtl
from PIL import ImageGrab

# 1. SETUP SCREEN
screen = trtl.getscreen()
screen.setup(1.0, 1.0, startx=0, starty=0)
screen.colormode(255)

user_message = screen.textinput("Secret Message", "Paste your long story here:")
if not user_message: user_message = "empty"

# 2. DRAWING SETUP (Smaller blocks = More data)
BLOCK_SIZE = 8  
CHARS_PER_ROW = 100 
START_X, START_Y = -400, 350 # Top left corner

painter = trtl.Turtle()
painter.penup()
painter.speed(0)
painter.shape("square")
# This scales the 20x20 turtle square down to our BLOCK_SIZE
painter.shapesize(BLOCK_SIZE / 20) 
painter.goto(START_X, START_Y)

# 3. START BLOCK (Pure Green)
painter.color(0, 255, 0)
painter.stamp()

# 4. DRAW DATA
count = 1 
for char in user_message:
    # Shade of Red = ASCII value
    # We use (r, 120, 121) to distinguish it from the background
    painter.color(ord(char) % 256, 120, 121)
    
    col = count % CHARS_PER_ROW
    row = count // CHARS_PER_ROW
    
    painter.goto(START_X + (col * BLOCK_SIZE), START_Y - (row * BLOCK_SIZE))
    painter.stamp()
    count += 1

# 5. END BLOCK (Pure Red - tells the decoder to stop)
painter.goto(START_X + ((count % CHARS_PER_ROW) * BLOCK_SIZE), START_Y - ((count // CHARS_PER_ROW) * BLOCK_SIZE))
painter.color(255, 0, 0)
painter.stamp()

# 6. SAVE IMAGE
def create_image():
    painter.hideturtle()
    canvas = trtl.getcanvas()
    root = canvas.winfo_toplevel()
    # Adding a small delay to ensure drawing finishes
    root.update()
    x0 = root.winfo_rootx()
    y0 = root.winfo_rooty()
    x1 = x0 + root.winfo_width()
    y1 = y0 + root.winfo_height()
    ImageGrab.grab().crop((x0, y0, x1, y1)).save("output.png")

try:
    create_image()
    tk.messagebox.showinfo("Success", "Long message encoded to output.png!")
except:
    trtl.mainloop()