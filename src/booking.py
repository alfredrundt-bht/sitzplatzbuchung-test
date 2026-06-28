class SeatBooking:
    def __init__(self):
        self.booked_seats = set()

    def book_seat(self, seat_id: str):
        if not seat_id:
            raise ValueError("Sitzplatz-ID darf nicht leer sein.")

        if seat_id in self.booked_seats:
            raise ValueError("Sitzplatz ist bereits gebucht.")

        self.booked_seats.add(seat_id)

    def is_booked(self, seat_id: str) -> bool:
        return seat_id in self.booked_seats

    def cancel_booking(self, seat_id: str):
        if seat_id not in self.booked_seats:
            raise ValueError("Sitzplatz ist nicht gebucht.")

        self.booked_seats.remove(seat_id)
        