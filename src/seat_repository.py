class SeatRepository:
    def is_available(self, seat_id: str) -> bool:
        raise NotImplementedError("Datenbankzugriff ist im Unit-Test nicht verfügbar.")


class SeatReservationService:
    def __init__(self, repository: SeatRepository):
        self.repository = repository

    def reserve(self, seat_id: str) -> str:
        if not seat_id:
            raise ValueError("Sitzplatz-ID darf nicht leer sein.")

        if not self.repository.is_available(seat_id):
            raise ValueError("Sitzplatz ist nicht verfügbar.")

        return f"Sitzplatz {seat_id} wurde reserviert."