import json
import time
import hyperloglog


def load_ips(filename):
    """
    Генератор, який читає лог-файл рядок за рядком
    і повертає IP-адресу (поле remote_addr).
    """

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            try:
                log = json.loads(line)

                ip = log.get("remote_addr")

                if ip:
                    yield ip

            except json.JSONDecodeError:
                # Пропускаємо некоректні рядки
                continue


def exact_count(ip_generator):
    """
    Точний підрахунок унікальних IP за допомогою set().
    """

    unique_ips = set()

    for ip in ip_generator:
        unique_ips.add(ip)

    return len(unique_ips)


def approximate_count(ip_generator):
    """
    Наближений підрахунок унікальних IP
    за допомогою HyperLogLog.
    """

    # Похибка приблизно 1%
    hll = hyperloglog.HyperLogLog(0.01)

    for ip in ip_generator:
        hll.add(ip)

    return len(hll)


def print_results(exact, approx, exact_time, approx_time):
    """
    Виведення результатів у вигляді таблиці.
    """

    print("\nРезультати порівняння")
    print("-" * 60)

    print(f"{'':25}{'Точний підрахунок':>18}{'HyperLogLog':>18}")

    print(
        f"{'Унікальні елементи':25}"
        f"{exact:>18}"
        f"{approx:>18}"
    )

    print(
        f"{'Час виконання (сек.)':25}"
        f"{exact_time:>18.6f}"
        f"{approx_time:>18.6f}"
    )


if __name__ == "__main__":

    filename = "lms-stage-access.log"

    # -----------------------------
    # Точний підрахунок
    # -----------------------------

    start = time.perf_counter()

    exact = exact_count(load_ips(filename))

    exact_time = time.perf_counter() - start

    # -----------------------------
    # HyperLogLog
    # -----------------------------

    start = time.perf_counter()

    approx = approximate_count(load_ips(filename))

    approx_time = time.perf_counter() - start


    # -----------------------------
    # Результати
    # -----------------------------

    print_results(
        exact,
        approx,
        exact_time,
        approx_time
    )