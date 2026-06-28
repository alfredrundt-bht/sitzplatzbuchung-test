import pytest
from src.booking import SeatBooking


def test_book_seat_marks_seat_as_booked():
    booking = SeatBooking()

    booking.book_seat("A1")

    assert booking.is_booked("A1") is True


def test_new_seat_is_not_booked():
    booking = SeatBooking()

    assert booking.is_booked("A1") is False


def test_booking_same_seat_twice_raises_exception():
    booking = SeatBooking()
    booking.book_seat("A1")

    with pytest.raises(ValueError):
        booking.book_seat("A1")


def test_booking_empty_seat_id_raises_exception():
    booking = SeatBooking()

    with pytest.raises(ValueError):
        booking.book_seat("")


def test_cancel_booking_removes_seat():
    booking = SeatBooking()
    booking.book_seat("A1")

    booking.cancel_booking("A1")

    assert booking.is_booked("A1") is False