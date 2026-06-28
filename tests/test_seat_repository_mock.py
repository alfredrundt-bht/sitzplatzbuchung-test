import pytest
from unittest.mock import Mock
from src.seat_repository import SeatReservationService


def test_reserve_available_seat_with_mocked_repository():
    repository_mock = Mock()
    repository_mock.is_available.return_value = True

    service = SeatReservationService(repository_mock)

    result = service.reserve("A1")

    assert result == "Sitzplatz A1 wurde reserviert."
    repository_mock.is_available.assert_called_once_with("A1")


def test_reserve_unavailable_seat_raises_exception():
    repository_mock = Mock()
    repository_mock.is_available.return_value = False

    service = SeatReservationService(repository_mock)

    with pytest.raises(ValueError):
        service.reserve("A1")