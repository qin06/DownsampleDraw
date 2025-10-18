import cv2
import numpy as np

def pixelate_cluster(image_path, output_path,
                     pixel_size=20,      # 缩小步长（块大小）
                     num_colors=8,       # K-means 聚类颜色数
                     enlarge=1):         # 最终放大倍数，1=保持小图
    # 1. 读取
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(image_path)
    h, w = img.shape[:2]

    # 2. 真·缩小（像素块化）
    small = cv2.resize(img, (w // pixel_size, h // pixel_size),
                       interpolation=cv2.INTER_NEAREST)

    # 3. 颜色聚类
    Z = small.reshape((-1, 3)).astype(np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    _, labels, centers = cv2.kmeans(Z, num_colors, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
    centers = np.uint8(centers)
    quantized = centers[labels.flatten()].reshape(small.shape)

    # 4. 按需放大
    if enlarge != 1:
        quantized = cv2.resize(quantized, (0, 0), fx=enlarge, fy=enlarge,
                               interpolation=cv2.INTER_NEAREST)

    cv2.imwrite(output_path, quantized)
    print(f"saved: {output_path}  size={quantized.shape[1]}x{quantized.shape[0]}")

