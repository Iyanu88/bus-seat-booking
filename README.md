# Lagos to Ibadan bus booking

Book one of 18 seats on the 08:00 bus from Lagos to Ibadan.

## How to run it

You need Python 3.10 or newer.

```
python -m venv .venv
.venv\Scripts\activate        (Windows)
source .venv/bin/activate     (Mac/Linux)
pip install -r requirements.txt
uvicorn app:app --port 8000
```

Open http://localhost:8000

To test 20 people booking one seat at once, keep the app running and
run `python test_booking.py` in a second terminal. It makes one real booking.
To clear all bookings, stop the app and delete `bookings.json`.

## Choices and next steps

- I used FastAPI because I know Python and it checks the booking details for me.
- A lock covers both checking and saving a seat, so two people cannot get the same one.
- Bookings are in a JSON file, which is simple but only safe with one copy of the app running.
- With more time, I would use a database, then add cancellations and an admin page.