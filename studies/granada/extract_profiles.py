"""Digitize Figure 6 of doi:10.3390/app9214711 from its full-resolution PNG."""
import csv
import sys
from PIL import Image

im = Image.open(sys.argv[1]).convert("RGB")
# Plot coordinates on a 800-pixel-high preview, rescaled to original pixels.
scale = im.height / 800
plots = [
    ("water treatment", "winter",64,579,42,184,35),
    ("water treatment", "summer",656,1170,42,184,35),
    ("administration", "winter",62,579,314,450,50),
    ("administration", "summer",653,1170,314,450,25),
    ("warehouse refrigeration", "winter",64,580,581,714,7),
    ("warehouse refrigeration", "summer",656,1173,581,714,40),
]
writer = csv.writer(sys.stdout)
writer.writerow(["meter","season","hour_of_week","approx_kwh","interpolated"])
for meter, season, left, right, top, base, ymax in plots:
    heights = []
    for hour in range(168):
        # Bars align with the hourly tick marks. Ignore red day dividers and axes.
        x0 = left + (hour + 0.05) * (right-left)/168
        height = 0
        for y in range(round(top*scale)+3, round(base*scale)-2):
            found = False
            for x in range(round(x0*scale)-3, round(x0*scale)+4):
                r,g,b = im.getpixel((x,y))
                if meter == "administration":
                    found = b-r > 30 and b > g
                elif meter == "warehouse refrigeration":
                    found = g-r > 15 and g-b > 15
                else:
                    found = max(r,g,b)-min(r,g,b) < 12 and max(r,g,b) < 218
                if found:
                    break
            if found:
                height = (base-y/scale) * ymax/(base-top)
                break
        heights.append(height if height and hour % 24 else None)
    for hour, height in enumerate(heights):
        inferred = height is None
        if inferred:
            before = next((i for i in range(hour-1, -1, -1) if heights[i] is not None), None)
            after = next((i for i in range(hour+1, 168) if heights[i] is not None), None)
            if before is None:
                height = heights[after]
            elif after is None:
                height = heights[before]
            else:
                height = heights[before] + (heights[after]-heights[before]) * (hour-before)/(after-before)
        writer.writerow([meter,season,hour,round(height,2),int(inferred)])
