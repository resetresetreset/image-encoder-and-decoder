from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, UnidentifiedImageError


# ============================ ШИФР АРНОЛЬДА ============================

class ArnoldCipher:
    def __init__(self, image, key1, key2, key3):
        self.image = image
        self.size = max(image.shape[:2])
        self.key1 = int(key1)
        self.key2 = int(key2)
        self.key3 = key3

        self.period = self.find_period(self.size)
        self.mix_count = self.key_reading_for_mixing(self.period, self.key1)
        self.cipher_key = self.transform_key(self.key3)

    @staticmethod
    def find_period(N, max_iter=1_000_000):
        A = np.array([[2, 1], [1, 1]]) % N
        M = A.copy()
        period = 1
        while not np.array_equal(M, np.eye(2, dtype=int)):
            M = (M @ A) % N
            period += 1
            if period > max_iter:
                raise RuntimeError("Период не найден")
        return period

    @staticmethod
    def transform_key(key):
        return [ord(c) for c in key]

    @staticmethod
    def key_reading_for_mixing(period, key):
        return period // 2 + ((-1) ** (period // (key % period + 1))) * ((key + period) % int(0.1 * period))

    @staticmethod
    def cat_arnold(image, itera, length):
        f = [[1, 0], [0, 1]]
        for _ in range(itera):
            f = [
                [(f[0][0] + f[1][0]) % length, (f[0][1] + f[1][1]) % length],
                [(f[0][0] + 2 * f[1][0]) % length, (f[0][1] + 2 * f[1][1]) % length],
            ]
        new_img = np.zeros_like(image)
        for x in range(length):
            for y in range(length):
                new_img[(f[0][0] * x + f[0][1] * y) % length][(f[1][0] * x + f[1][1] * y) % length] = image[x][y]
        return new_img

    @staticmethod
    def cat_arnold2(image, itera, length):
        f = [[1, 0], [0, 1]]
        for _ in range(itera):
            f = [
                [(2 * f[0][0] + f[1][0]) % length, (2 * f[0][1] + f[1][1]) % length],
                [(f[0][0] + f[1][0]) % length, (f[0][1] + f[1][1]) % length],
            ]
        new_img = np.zeros_like(image)
        for x in range(length):
            for y in range(length):
                new_img[(f[0][0] * x + f[0][1] * y) % length][(f[1][0] * x + f[1][1] * y) % length] = image[x][y]
        return new_img

    def poly_plus(self, image):
        l = len(self.cipher_key)
        cou = 0
        for x in range(len(image)):
            for y in range(len(image)):
                for ch in range(3):
                    image[x][y][ch] = (int(image[x][y][ch]) + self.cipher_key[cou]) % 256
                cou = (cou + 1) % l
        return image

    def poly_minus(self, image):
        l = len(self.cipher_key)
        cou = 0
        for x in range(len(image)):
            for y in range(len(image)):
                for ch in range(3):
                    image[x][y][ch] = (int(image[x][y][ch]) - self.cipher_key[cou]) % 256
                cou = (cou + 1) % l
        return image

    def encoding_image(self):
        img = self.image.copy()
        for _ in range(self.key2):
            img = self.cat_arnold(img, self.period - self.mix_count, self.size)
            img = self.poly_plus(img)
            img = self.cat_arnold2(img, self.period - self.mix_count, self.size)
        return img

    def decoding_image(self):
        img = self.image.copy()
        for _ in range(self.key2):
            img = self.cat_arnold2(img, self.mix_count, self.size)
            img = self.poly_minus(img)
            img = self.cat_arnold(img, self.mix_count, self.size)
        return img


# ============================ УТИЛИТЫ ============================

def to_square(arr):
    a, b = arr.shape[:2]
    if a == b:
        return arr
    channels = arr.shape[2] if arr.ndim == 3 else 1
    if a > b:
        black_column = np.zeros((a - b, channels), dtype=arr.dtype)
        return np.array([np.concatenate([black_column, arr[i]]) for i in range(a)])
    else:
        black_string = np.zeros((b - a, b, channels), dtype=arr.dtype)
        return np.concatenate([black_string, arr])


# ============================ ВВОД ============================

def ask_image_path(prompt: str = "Введите путь к изображению: ") -> str:
    """Запрашивает путь, пока не будет указан существующий файл."""
    while True:
        raw = input(prompt).strip().strip('"').strip("'")
        path = Path(raw)
        if path.is_file():
            return str(path)
        print(f"Файл не найден: {path}")


def ask_choice(prompt: str, valid: set[str], error: str = "ошибка") -> str:
    value = input(prompt).strip()
    while value not in valid:
        print(error)
        value = input(prompt).strip()
    return value


def ask_int(prompt: str, max_value: int | None = None, error: str = "error") -> int:
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print(error)
            continue
        value = int(raw)
        if max_value is not None and value > max_value:
            print(f"Число должно быть меньше {max_value}.")
            continue
        return value


# ============================ ПАЙПЛАЙН ============================

def load_image(path: str) -> np.ndarray:
    img = Image.open(path).convert("RGB")
    return to_square(np.array(img))


def show_image(image: np.ndarray) -> None:
    plt.imshow(image, cmap='gray')
    plt.axis('off')
    plt.show()


def main() -> None:
    # 1. Путь к изображению
    path = ask_image_path()

    # 2. Загрузка
    try:
        redacted_image = load_image(path)
    except (OSError, UnidentifiedImageError) as e:
        print(f"Не удалось открыть изображение: {e}")
        return

    show_image(redacted_image)

    # 3. Действие
    target = ask_choice(
        "что вы хотите сделать:\nвведите цифру(1-шифровка, 2-дешифровка):",
        valid={"1", "2"},
    )

    # 4. Ключи
    key1 = ask_int("Введите ключ шифрования 1 (число):")
    key2 = ask_int("Введите ключ шифрования 2 (число <= 30):", max_value=30)
    key3 = input("Введите ключ шифрования 3 (пароль):").strip()
    if not key3:
        print("Пароль не может быть пустым.")
        return

    # 5. Шифрование / дешифрование
    cipher = ArnoldCipher(redacted_image, key1, key2, key3)
    result = cipher.encoding_image() if target == "1" else cipher.decoding_image()

    # 6. Показ результата
    show_image(result)


if __name__ == "__main__":
    main()