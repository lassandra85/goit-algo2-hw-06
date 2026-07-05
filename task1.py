from typing import Dict, List


class BloomFilter:

    def __init__(self, size: int, num_hashes: int):
      
        self.size = size
        self.num_hashes = num_hashes

        self.bit_array = [0] * size

    def _hashes(self, item: str):
       
        for i in range(self.num_hashes):
            yield hash(f"{item}{i}") % self.size

    def add(self, item: str):
    
        for index in self._hashes(item):
            self.bit_array[index] = 1

    def contains(self, item: str) -> bool:
      
        for index in self._hashes(item):
            if self.bit_array[index] == 0:
                return False

        return True


def check_password_uniqueness(
        bloom: BloomFilter,
        passwords: List[str]
) -> Dict[str, str]:

    results = {}

    for password in passwords:

        # Перевірка коректності даних
        if not isinstance(password, str) or password == "":
            results[str(password)] = "некоректний пароль"
            continue

        if bloom.contains(password):
            results[password] = "вже використаний"
        else:
            results[password] = "унікальний"

    return results


if __name__ == "__main__":

    # Створення Bloom Filter
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Існуючі паролі
    existing_passwords = [
        "password123",
        "admin123",
        "qwerty123"
    ]

    # Додаємо їх у фільтр
    for password in existing_passwords:
        bloom.add(password)

    # Нові паролі для перевірки
    new_passwords = [
        "password123",
        "newpassword",
        "admin123",
        "guest",
        "",
        None,
        12345
    ]

    # Перевірка
    results = check_password_uniqueness(bloom, new_passwords)

    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' — {status}.")