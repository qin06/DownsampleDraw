# DownsampleDraw
__DownsampleDraw__ 是一个有趣的小工具，它能把图片「像素风」化，再用 turtle 把结果「画」出来。(应付作业时的突发奇想)

核心流程：  
1. 下采样 + K-Means 聚类 → 8 色像素图  
2. 量化索引 → zlib + base85 压缩 → 可直接硬编码到源码里的字符串  
3. turtle 逐行实时绘制，像搭积木一样把原图拼回来  

## 效果:  
### 原图:  
![原图](demo/input.jpg)  
### 像素风预览:  
![像素风预览](demo/output.jpg)  
### pygame绘制:  
![pygame绘制](demo/pygame.gif)  
  
## 快速开始  
```angular2html
# 1. 克隆
git clone https://github.com/qin06/DownsampleDraw.git
cd DownsampleDraw

# 2. 安装依赖
pip install -r requirements.txt   # opencv-python pillow numpy

# 3. 放一张图
cp path/to/your_image.jpg input.jpg     # 添加自己的图片到项目目录

# 4. 一键跑
python main.py

```
## 文件说明
|文件| 作用                       |
|----|--------------------------|
|main.py| 主程序                      |
|Compression.py| 下采样 + K-Means 聚类生成 8 色小图 |
|Quantification.py| 生成索引矩阵并落盘 output_data.txt |
|Coding.py| 把索引矩阵压缩成 base 字符串，供硬编码   |
|picture_drawing.py| turtle实时绘制核心             |
|pngtojpg.py| 可选：把带透明通道的 PNG 转成白底 JPG  |

## 其他说明
### 可调参数
```
PIXEL_SIZE = 8      # 下采样块大小，越小越精细
NUM_COLORS = 8      # 固定 8 色，可改
ENLARGE    = 2      # 预览图放大倍数
```
- 图片尺寸过大时，请适当调整 `PIXEL_SIZE` 参数，以节省内存和处理时间。
- 运行 `main.py` 后，会在 `output` 文件夹下生成 `output.jpg` 和 `output_data.txt` 文件。

### 把结果硬编码到代码里
>`Coding.py`会生成 `coding_data.txt`, 里面有编码压缩后的图片数据，可以把字符串粘到 `picture_drawing.py` 底部的 `picture_data` 变量，即可 脱离图片文件 运行：  
> ```python picture_drawing.py```
> 这样就能把绘图程序分享给别人，让他们也能用 `picture_drawing.py` 直接画出原图的像素风，而不用其他部分的代码。
## 开源协议
MIT © 2025 qin06  
欢迎 PR & Star ⭐