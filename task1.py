import hashlib

class BloomFilter:
    def __init__(self, size: int =1000, num_hashes: int = 3):
        if size<=0 or num_hashes<=0:
            raise ValueError
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def _hashes(self, item: str):

        if not isinstance(item, str):
            item = str(item)
        for i in range(self.num_hashes):
            hash_value = int(hashlib.md5((item + str(i)).encode()).hexdigest(), 16)
            yield hash_value % self.size

    def add(self, item: str):

        if not item:
            return
        for position in self._hashes(item):
            self.bit_array[position] = 1

    def __contains__(self, item: str) -> bool:
        
        if not item:
            return False
        return all(self.bit_array[position] for position in self._hashes(item))

    
def check_password_uniqueness(bloom_filter: BloomFilter, passwords: list[str]) -> dict:
   
    if not isinstance(passwords, list):
        raise TypeError("Очікується список паролів.")

    results = {}
    for pwd in passwords:
        if not isinstance(pwd, str) or not pwd.strip():
            results[pwd] = "некоректне значення"
            continue

        if pwd in bloom_filter:
            results[pwd] = "вже використаний"
        else:
            bloom_filter.add(pwd)
            results[pwd] = "унікальний"

    return results

# === Приклад використання ===
if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' — {status}.")
