import time
import thumby
import math

# BITMAP: width: 32, height: 32
# BITMAP: width: 32, height: 32
bitmap3 = bytearray([0,0,0,0,0,128,64,128,0,0,0,0,128,64,128,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
           0,0,248,4,1,16,8,8,145,64,64,145,8,8,16,1,4,248,128,128,128,128,128,128,128,128,128,128,128,64,96,48,
           0,0,3,4,8,8,8,8,9,10,10,9,8,8,8,8,4,3,0,31,0,31,0,0,31,0,0,0,31,0,0,0,
           0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0])

thumbySprite = thumby.Sprite(32, 32, bitmap3)

# Set the FPS (without this call, the default fps is 30)
thumby.display.setFPS(60)

while(1):
    t0 = time.ticks_ms()   # Get time (ms)
    thumby.display.fill(0) # Fill canvas to black

    bobRate = 250 # Set arbitrary bob rate (higher is slower)
    bobRange = 5  # How many pixels to move the sprite up/down (-5px ~ 5px)

    # Calculate number of pixels to offset sprite for bob animation
    bobOffset = math.sin(t0 / bobRate) * bobRange

    # Center the sprite using screen and bitmap dimensions and apply bob offset
    thumbySprite.x = int((thumby.display.width/2) - (32/2))
    thumbySprite.y = int(round((thumby.display.height/2) - (32/2))+bobOffset)

    # Display the bitmap using bitmap data, position, and bitmap dimensions
    thumby.display.drawSprite(thumbySprite)
    thumby.display.update()