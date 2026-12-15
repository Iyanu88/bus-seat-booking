import json
import os
from pathlib import Path
from threading import Lock
from typing import Annotated

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, StringConstraints

FILE = Path("bookings.json")
TOTAL_SEATS = 18

app = FastAPI(title="Lagos to Ibadan, 08:00")
lock = Lock()


# What someone must send to book a seat
class Booking(BaseModel):
    seat: Annotated[int, Field(ge=1, le=TOTAL_SEATS)]
    name: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=2, max_length=60)
    ]
    phone: Annotated[
        str, StringConstraints(strip_whitespace=True, pattern=r"^\+?[0-9]{10,15}$")
    ]


# Read the saved bookings (empty if nobody has booked yet)
def load_bookings():
    if not FILE.exists():
        return {}
    return json.loads(FILE.read_text(encoding="utf-8"))


# Save the bookings to the file
def save_bookings(bookings):
    temp = Path("bookings.tmp")
    temp.write_text(json.dumps(bookings, indent=2), encoding="utf-8")
    os.replace(temp, FILE)


# Show all 18 seats and whether each one is free
@app.get("/api/seats")
def list_seats():
    with lock:
        bookings = load_bookings()
    return [
        {"seat": n, "free": str(n) not in bookings}
        for n in range(1, TOTAL_SEATS + 1)
    ]


# Book a seat, only if it is still free
@app.post("/api/bookings", status_code=201)
def book_seat(booking: Booking):
    key = str(booking.seat)
    with lock:
        bookings = load_bookings()
        if key in bookings:
            raise HTTPException(409, "Sorry, that seat has just been taken.")
        bookings[key] = {"name": booking.name, "phone": booking.phone}
        save_bookings(bookings)
    return {"message": f"Seat {booking.seat} is booked for {booking.name}."}


# Show the booking page
@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))