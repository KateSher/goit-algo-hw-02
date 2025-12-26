from queue import Queue
import random
import time

q = Queue()     # FIFO-черга заявок
req_id = 1      # лічильник для унікальних номерів

SLEEP_LOOP = 0.8
SLEEP_PROC = (0.2, 0.7)


def generate_request() -> None:
    """Створює нову заявку та додає її в чергу."""
    global req_id
    q.put(req_id)
    print(f"+ Додано заявку #{req_id}")
    req_id += 1


def process_request() -> None:
    """Знімає першу заявку з черги та імітує обробку."""
    if q.empty():
        print("! Черга пуста")
        return

    rid = q.get()  # дістаємо найстарішу заявку (FIFO)
    print(f"* Обробка заявки #{rid}")
    time.sleep(random.uniform(*SLEEP_PROC))  # імітація часу обробки


def main() -> None:
    print("Сервісний центр: генерація та обробка заявок (Ctrl+C — вихід)")
    try:
        while True:
            generate_request()
            process_request()
            time.sleep(SLEEP_LOOP)
    except KeyboardInterrupt:
        print("\nЗавершено користувачем.")


if __name__ == "__main__":
    main()