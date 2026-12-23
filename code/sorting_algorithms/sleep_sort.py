# Joke sort: each thread sleeps for its number, then appends it
# NOTE: non-negative numbers only, timing can make it wrong
from threading import Thread
from time import sleep


def sleep_sort(arr: list ) -> list:
    sorted_arr = []
    threads = []

    for num in arr:  # one thread per number
        thread = Thread(target=snorlax, args=(num, sorted_arr))
        threads.append(thread)

    for thread in threads:
        thread.start( )  # start them all

    for thread in threads:
        thread.join()  # wait for them all

    return sorted_arr

def snorlax(num: float, arr: list) -> None:
    sleep(num / 1000.0)  # bigger number = longer sleep
    arr.append(num)
