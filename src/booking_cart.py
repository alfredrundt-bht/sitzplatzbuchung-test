class BookingCart:
    def __init__(self):
        self.selected_seats = []

    def add_seat(self, seat_id: str, price: float):
        self.selected_seats.append({
            "seat_id": seat_id,
            "price": price
        })

    def item_count(self) -> int:
        return len(self.selected_seats)

    def total_price(self) -> float:
        return sum(seat["price"] for seat in self.selected_seats)