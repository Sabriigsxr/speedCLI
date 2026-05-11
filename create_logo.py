from PIL import Image, ImageDraw, ImageFont

# Create image matching original size - widescreen format
width, height = 717, 400
img = Image.new('RGB', (width, height), color=(0, 0, 0))
draw = ImageDraw.Draw(img)

# Tan/beige color for logo
tan_color = (212, 175, 107)
white_color = (255, 255, 255)

# Try to load fonts - scale appropriately for image size
try:
    title_font = ImageFont.truetype('C:\\Windows\\Fonts\\arial.ttf', 90)
    subtitle_font = ImageFont.truetype('C:\\Windows\\Fonts\\arial.ttf', 32)
except:
    title_font = ImageFont.load_default()
    subtitle_font = title_font

# Draw horse head (simplified geometric shape) - scaled to fit image
# Main head circle
draw.ellipse([40, 60, 160, 180], fill=tan_color)

# Ear
draw.polygon([(135, 60), (185, 30), (155, 95)], fill=tan_color)

# Muzzle
draw.polygon([(155, 120), (205, 105), (190, 165)], fill=tan_color)

# Motion lines (speed effect)
motion_positions = [(15, 80), (20, 110), (10, 140)]
for mx, my in motion_positions:
    draw.rectangle([mx, my, mx + 25, my + 10], fill=tan_color)
    draw.rectangle([mx, my + 15, mx + 35, my + 28], fill=tan_color)
    draw.rectangle([mx, my + 35, mx + 22, my + 47], fill=tan_color)

# Draw SPEEDLINE text - positioned right, centered vertically
draw.text((235, 100), 'SPEEDLINE', fill=white_color, font=title_font)

# Draw FREIGHT LOGISTIC text
draw.text((340, 210), 'FREIGHT LOGISTIC', fill=tan_color, font=subtitle_font)

# Save as PNG
img.save('speedline_logo.png')
print('SpeedLine logo created: speedline_logo.png')
