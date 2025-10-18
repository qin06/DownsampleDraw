import Compression, Coding, Quantification, picture_drawing

def main():
    # 像素化
    Compression.pixelate_cluster("input.jpg", "output.jpg", pixel_size=8, num_colors=8, enlarge=2)
    # 量化
    color_list = Quantification.build("output.jpg")
    # 编码压缩量化数据，可以把图像数据(保存在coding_data.txt)硬编码到代码里，用于分享
    data = Coding.coding()
    # print(repr(data))
    # 绘制
    picture_drawing.draw_picture(data, color_list)

if __name__ == '__main__':
    main()