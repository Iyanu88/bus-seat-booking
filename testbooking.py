import json
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from urllib.error import HTTPError
from urllib.request import Request, urlopen

URL = "http://127.0.0.1:8000"
PEOPLE = 20
barrier = Barrier(PEOPLE)


def book(person, seat):
    body = {"seat": seat, "name": f"Person {person}", "phone": f"080{person:08d}"}
    request = Request(
        f"{URL}/api/bookings",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    barrier.wait()  # hold everyone here, then release them together
    try:
        with urlopen(request) as response:
            return response.status
    except HTTPError as error:
        return error.code


with urlopen(f"{URL}/api/seats") as response:
    seat = next(s["seat"] for s in json.load(response) if s["free"])

with ThreadPoolExecutor(PEOPLE) as pool:
    codes = list(pool.map(lambda person: book(person, seat), range(PEOPLE)))

print(f"Seat {seat}: {codes.count(201)} booked, {codes.count(409)} refused")
assert codes.count(201) == 1 and codes.count(409) == PEOPLE - 1
print("PASS")