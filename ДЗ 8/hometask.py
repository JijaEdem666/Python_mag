import cv2
import numpy as np
import re
import matplotlib.pyplot as plt
import os


def process_image(image_path=None):
    if image_path:
        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            print("Ошибка: Не удалось загрузить изображение.")
            img = None
    else:
        img = None

    if img is None:
        img = np.ones((160, 160), dtype=np.uint8) * 255
        block_sz = 16
        for r, c in [(2, 2), (2, 4), (4, 2), (4, 4)]:
            img[r * block_sz:(r + 1) * block_sz, c * block_sz:(c + 1) * block_sz] = 0

    block_size = 16

    h, w = img.shape
    h_crop = (h // block_size) * block_size
    w_crop = (w // block_size) * block_size
    img_cropped = img[:h_crop, :w_crop]

    _, binary_img = cv2.threshold(img_cropped, 127, 255, cv2.THRESH_BINARY)

    downsampled_matrix = []

    for i in range(0, h_crop, block_size):
        row = []
        for j in range(0, w_crop, block_size):
            block = binary_img[i:i + block_size, j:j + block_size]

            if np.mean(block) < 127:
                row.append(1)
            else:
                row.append(0)
        downsampled_matrix.append(row)

    downsampled_matrix = np.array(downsampled_matrix)

    flat_array = downsampled_matrix.flatten()
    encoded_string = "".join(str(x) for x in flat_array)

    print(f"Длина символьной строки (количество патчей): {len(encoded_string)}")
    print(f"Кодирование (первые 50 символов): r'{encoded_string[:50]}...'")

    W = downsampled_matrix.shape[1]

    if W >= 3 and downsampled_matrix.shape[0] >= 3:

        regex_pattern = f"(?=101.{{{W - 3}}}000.{{{W - 3}}}101)"

        matches = re.findall(regex_pattern, encoded_string)
        print(f"Найдено паттернов 'крест': {len(matches)}")

        plt.figure(figsize=(6, 6))
        plt.imshow(downsampled_matrix, cmap='gray_r', interpolation='nearest')
        plt.title("Матрица закодированных блоков\n(черный = 1, белый = 0)")
        plt.grid(color='red', linestyle='-', linewidth=0.5)
        plt.xticks(np.arange(-.5, W, 1), [])
        plt.yticks(np.arange(-.5, downsampled_matrix.shape[0], 1), [])
        plt.savefig("result.png", bbox_inches='tight', dpi=150)
        plt.show()
    else:
        print("Изображение слишком маленькое для поиска паттерна 3x3.")

process_image(image_path="img_examples/example3.png")