# producer_consumer_input_easy.py
# Simple Producer–Consumer using threading and semaphores (easy version)

import threading
import time
import random

def producer(total_items, buffer, MAX, empty, full, mutex):
    for i in range(1, total_items + 1):
        item = f"item-{i}"
        empty.acquire()          # wait if buffer is full
        mutex.acquire()          # lock shared buffer
        buffer.append(item)
        print(f"[Producer] Produced {item} | Buffer = {buffer}")
        mutex.release()          # unlock
        full.release()           # signal that item is produced
        time.sleep(random.random() * 0.5)

def consumer(total_items, buffer, empty, full, mutex):
    for i in range(1, total_items + 1):
        full.acquire()           # wait if buffer empty
        mutex.acquire()
        item = buffer.pop(0)
        print(f"    [Consumer] Consumed {item} | Buffer = {buffer}")
        mutex.release()
        empty.release()          # signal that one slot is free
        time.sleep(random.random() * 0.7)

def main():
    MAX = int(input("Enter buffer capacity: "))
    total_items = int(input("Enter total items to produce: "))

    buffer = []
    empty = threading.Semaphore(MAX)
    full = threading.Semaphore(0)
    mutex = threading.Semaphore(1)

    p = threading.Thread(target=producer, args=(total_items, buffer, MAX, empty, full, mutex))
    c = threading.Thread(target=consumer, args=(total_items, buffer, empty, full, mutex))

    p.start()
    c.start()
    p.join()
    c.join()

    print("\nAll items produced & consumed successfully!")

if __name__ == "__main__":
    main()
