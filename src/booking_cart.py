class BookingCart:
    def __init__(self):
        self.selected_seats = []

    def add_seat(self, seat_id: str, price: float):
        if not seat_id:
            raise ValueError("Sitzplatz-ID darf nicht leer sein.")
        if price < 0:
            raise ValueError("Preis darf nicht negativ sein.")

        self.selected_seats.append({
            "seat_id": seat_id,
            "price": price
        })

    def item_count(self) -> int:
        return len(self.selected_seats)

    def total_price(self) -> float:
        return sum(seat["price"] for seat in self.selected_seats)