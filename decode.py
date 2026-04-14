from PIL import Image

CHARS_PER_ROW = 100

try:
    im = Image.open("output.png").convert('RGB')
except:  
    print("ERROR: output.png not found")
    exit()

# --- FIND GREEN START BLOCK ---
start_pos = None
block_size = 0
for i in range(im.height):
    for j in range(im.width):
        r, g, b = im.getpixel((j, i))
        if r == 0 and g == 255 and b == 0: 
            start_pos = (j, i)
            temp_j = j
            while temp_j < im.width and im.getpixel((temp_j, i)) == (0, 255, 0):
                block_size += 1
                temp_j += 1
            break
    if start_pos: break

if not start_pos:
    print("Error: Could not find start block!")
    exit()

# --- DECODE ---
decoded = ""
finished = False

for row in range(200): # Scan up to 200 rows
    for col in range(CHARS_PER_ROW):
        if row == 0 and col == 0: continue 
        
        mid_x = start_pos[0] + (col * block_size) + (block_size // 2)
        mid_y = start_pos[1] + (row * block_size) + (block_size // 2)
        
        if mid_x < im.width and mid_y < im.height:
            r, g, b = im.getpixel((mid_x, mid_y))
            
            # STOP if we see Pure Red
            if r == 255 and g == 0 and b == 0:
                finished = True
                break
            
            # Only decode if it matches our "Data Signature" (G=120, B=121)
            if g == 120 and b == 121:
                decoded += chr(r)
        else: break
    if finished: break

print("\n--- DECODED STORY ---\n")
print(decoded)