from PIL import Image, ImageDraw, ImageFont
W, H = 1280, 720
im = Image.new("RGB", (W, H), (13, 17, 23)); d = ImageDraw.Draw(im)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; M = "/usr/local/share/fonts/JetBrainsMono/JetBrainsMono-Bold.ttf"
d.rectangle([0, 0, W, 14], fill=(63, 185, 80))
d.text((70, 90), "AI AGENTS", font=ImageFont.truetype(B, 110), fill=(230, 237, 243))
d.text((70, 215), "IN YOUR CI", font=ImageFont.truetype(B, 110), fill=(63, 185, 80))
y = 400
for t in ["ISSUE", "PR", "CI", "MERGE"]:
    pass
x = 70
for i, t in enumerate(["ISSUE", "PR", "CI", "MERGE"]):
    w = d.textlength(t, font=ImageFont.truetype(M, 52)) + 50
    d.rounded_rectangle([x, 410, x + w, 500], 14, outline=(63, 185, 80), width=5, fill=(22, 27, 34))
    d.text((x + w / 2, 455), t, font=ImageFont.truetype(M, 52), fill=(230, 237, 243), anchor="mm")
    x += w
    if i < 3:
        d.text((x + 28, 455), "→", font=ImageFont.truetype(B, 56), fill=(63, 185, 80), anchor="mm"); x += 56
d.text((70, 580), "The standard workflow  ·  Claude Code + Copilot", font=ImageFont.truetype(B, 38), fill=(139, 148, 158))
im.save("thumbnail.png")
