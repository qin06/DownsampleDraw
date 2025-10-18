from PIL import Image

png_path = "image.png"
jpg_path = "input.jpg"

with Image.open(png_path) as img:
    # 确保是 RGBA
    img = img.convert("RGBA")

    # 新建白色背景（RGB）
    bg = Image.new("RGBA", img.size, (255, 255, 255, 255))

    # 正确合成透明度
    final = Image.alpha_composite(bg, img)

    # 去掉 alpha 通道，保存为 JPG
    final.convert("RGB").save(jpg_path, "JPEG", quality=95)

print("✅ 转换完成，透明区域已正确填充白色")