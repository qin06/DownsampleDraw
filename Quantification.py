from PIL import Image
import numpy as np

# ---------- 参数 ----------
COLOR_CNT  = 8              # 固定颜色种类数量
# --------------------------

def build_palette(img: Image.Image, k=8):
    """
    用 Pillow 内置的量化器把图片强制变成恰好 k 种颜色，
    返回调色板（k×3 的 uint8 数组）和索引图（L 模式）。
    """
    img_p = img.convert('RGB').quantize(colors=k, method=Image.FASTOCTREE, dither=0)
    palette = np.array(img_p.getpalette(), dtype=np.uint8)[:k*3].reshape(k, 3)
    idx = np.array(img_p, dtype=np.uint8)   # 0~k-1 的索引矩阵
    return palette, idx

def build(img_path):
    # 读图
    img = Image.open(img_path)

    # 8 色量化
    palette, idx = build_palette(img, k=COLOR_CNT)
    print('调色板 (BGR 顺序):')
    print(list(map(tuple, palette.tolist())))
    x = idx.tolist()

    with open('output_data.txt', 'w') as f:
        for row in x:
            for i in row:
                f.write(str(i))
            f.write('\n')

    print('量化完成')
    return list(map(tuple, palette.tolist()))
