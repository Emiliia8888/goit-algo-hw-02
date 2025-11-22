from queue import Queue
from random import randint
from time import sleep

counter = 0
queue = Queue()

def generate_request():
    global counter
    counter += 1
    queue.put(f"Task {counter}")
    print(f"Generated task {counter}")

def process_request():
    if queue.qsize() > 0:
        application = queue.get()
        print(f"Processing application: {application}")
        sleep(0.5)
    else:
        print(f"Queue is empty")

def main():
    while True:
        if randint(0, 1) == 0:
            generate_request()
        process_request()


if __name__ == "__main__":
    main()