from src.booking_cart import BookingCart


def test_new_booking_cart_is_empty():
    cart = BookingCart()

    assert cart.item_count() == 0
    assert cart.total_price() == 0


def test_add_seat_to_booking_cart():
    cart = BookingCart()

    cart.add_seat("A1", 12.50)

    assert cart.item_count() == 1
    assert cart.total_price() == 12.50
    