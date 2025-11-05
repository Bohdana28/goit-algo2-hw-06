import re
import time
import pandas as pd
from hyperloglog import HyperLogLog


def load_ips_from_log(file_path: str):
    """
    Завантажуємо IP-адреси з лог-файлу, ігноруючи некоректні рядки.
    """
    ip_pattern = re.compile(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b")
    ips = []

    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            match = ip_pattern.search(line)
            if match:
                ips.append(match.group())

    return ips


def count_unique_exact(ips: list[str]) -> int:
    """
    Точний підрахунок унікальних IP через структуру set.
    """
    return len(set(ips))


def count_unique_hll(ips: list[str], error_rate: float = 0.01) -> float:
    """
    Наближений підрахунок унікальних IP через HyperLogLog.
    error_rate = 0.01 → похибка ~1%
    """
    hll = HyperLogLog(error_rate)
    for ip in ips:
        hll.add(ip)
    return len(hll)


def compare_methods(file_path: str):
    """
    Порівнюємо точний підрахунок і HyperLogLog за кількістю унікальних елементів та часом виконання.
    """
    # Завантаження IP-адрес
    print("Завантаження даних...")
    ips = load_ips_from_log(file_path)
    print(f"Знайдено {len(ips):,} IP-адрес у лог-файлі\n")

    # --- Точний підрахунок ---
    start = time.time()
    exact_count = count_unique_exact(ips)
    exact_time = time.time() - start

    # --- HyperLogLog ---
    start = time.time()
    hll_count = count_unique_hll(ips)
    hll_time = time.time() - start

    # --- Формування таблиці ---
    df = pd.DataFrame({
        "Метод": ["Точний підрахунок", "HyperLogLog"],
        "Унікальні елементи": [exact_count, round(hll_count, 2)],
        "Час виконання (сек.)": [round(exact_time, 4), round(hll_time, 4)]
    })

    print("\nРезультати порівняння:\n")
    print(df.to_string(index=False))


if __name__ == "__main__":
    log_file = "./lms-stage-access.log"  
    compare_methods(log_file)