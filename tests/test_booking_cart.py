from src.booking_cart import BookingCart


def test_new_booking_cart_is_empty():
    cart = BookingCart()

    assert cart.item_count() == 0
    assert cart.total_price() == 0
    