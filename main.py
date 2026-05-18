import cv2
import numpy as np
import matplotlib.pyplot as plt

# ЗАВАНТАЖЕННЯ ЗОБРАЖЕННЯ

img_path = "images/test.jpg"

img = cv2.imread(img_path)

# Перевірка чи існує файл
if img is None:
    print("Помилка: файл не знайдено")
    exit()

# Перетворення кольорів BGR -> RGB
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# ПАРАМЕТРИ

# Розмір одного блоку
block_size = 32

# Розміри зображення
height, width, _ = img.shape

# Перевірка розміру
if height < block_size or width < block_size:
    print("Помилка: зображення занадто маленьке")
    exit()

# РОЗБИТТЯ ЗОБРАЖЕННЯ НА БЛОКИ

blocks = []

for y in range(0, height - block_size + 1, block_size):

    for x in range(0, width - block_size + 1, block_size):

        part = img[y:y + block_size, x:x + block_size]

        blocks.append(part)

# Кількість блоків
num_blocks = len(blocks)

# ШИФРУВАННЯ

# Створення масиву індексів
indices = np.arange(num_blocks)

# Випадкове перемішування
np.random.shuffle(indices)

# Перемішані блоки
encrypted_blocks = []

for index in indices:

    encrypted_blocks.append(blocks[index])

# Копія оригінального зображення
encrypted_img = img.copy()

counter = 0

# Формування зашифрованого зображення
for y in range(0, height - block_size + 1, block_size):

    for x in range(0, width - block_size + 1, block_size):

        encrypted_img[y:y + block_size, x:x + block_size] = encrypted_blocks[counter]

        counter += 1

# ДЕШИФРУВАННЯ

# Масив для відновлених блоків
restored_blocks = [None] * num_blocks

# Повернення блоків на свої місця
for i in range(num_blocks):

    restored_blocks[indices[i]] = encrypted_blocks[i]

# Створення копії
decrypted_img = img.copy()

counter = 0

# Формування зображення
for y in range(0, height - block_size + 1, block_size):

    for x in range(0, width - block_size + 1, block_size):

        decrypted_img[y:y + block_size, x:x + block_size] = restored_blocks[counter]

        counter += 1


plt.figure(figsize=(15, 5))

# Оригінал
plt.subplot(1, 3, 1)
plt.imshow(img)
plt.title("Оригінал")
plt.axis("off")

# Зашифроване
plt.subplot(1, 3, 2)
plt.imshow(encrypted_img)
plt.title("Зашифроване")
plt.axis("off")

# Відновлене
plt.subplot(1, 3, 3)
plt.imshow(decrypted_img)
plt.title("Відновлене")
plt.axis("off")

plt.tight_layout()

plt.show()