class BookingCart:
    def __init__(self):
        self.items = []

    def add_seat(self, seat_id: str, price: float):
        self.items.append({
            "seat_id": seat_id,
            "price": price
        })

    def item_count(self) -> int:
        return len(self.items)

    def total_price(self) -> float:
        return sum(item["price"] for item in self.items)