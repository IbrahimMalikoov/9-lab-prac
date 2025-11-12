class RoomBookingSystem:
    """Подсистема для бронирования номеров."""
    def check_availability(self, room_type: str) -> bool:
        print(f"Проверка доступности номера типа '{room_type}'...")
        return True

    def book_room(self, room_number: int):
        print(f"Номер {room_number} успешно забронирован.")

    def cancel_booking(self, room_number: int):
        print(f"Бронирование номера {room_number} отменено.")

class RestaurantSystem:
    """Подсистема для управления рестораном."""
    def book_table(self, table_number: int):
        print(f"Стол {table_number} забронирован в ресторане.")

    def order_food(self, room_number: int, food_items: list):
        print(f"Заказ еды {food_items} в номер {room_number}.")

    def cancel_table_booking(self, table_number: int):
        print(f"Бронирование стола {table_number} отменено.")

class EventManagementSystem:
    """Подсистема для организации мероприятий."""
    def book_conference_room(self, room_name: str):
        print(f"Конференц-зал '{room_name}' забронирован.")

    def order_equipment(self, equipment: list):
        print(f"Заказано оборудование для мероприятия: {equipment}.")

    def cancel_event_booking(self, room_name: str):
        print(f"Бронирование зала '{room_name}' для мероприятия отменено.")

class CleaningService:
    """Подсистема для службы уборки."""
    def schedule_cleaning(self, room_number: int, date: str):
        print(f"Уборка номера {room_number} запланирована на {date}.")

    def request_immediate_cleaning(self, room_number: int):
        print(f"Срочная уборка запрошена для номера {room_number}.")

class TaxiService:
    """Подсистема для заказа такси."""
    def order_taxi(self, address: str, time: str):
        print(f"Такси заказано по адресу {address} на {time}.")


class HotelFacade:
    """
    Фасад, который предоставляет единый интерфейс для взаимодействия
    с подсистемами отеля.
    """
    def __init__(self):
        # Инициализация всех подсистем при создании фасада
        self._room_booking = RoomBookingSystem()
        self._restaurant = RestaurantSystem()
        self._event_management = EventManagementSystem()
        self._cleaning = CleaningService()
        self._taxi = TaxiService()

    def book_room_with_services(self, room_number: int, room_type: str, food_order: list, cleaning_date: str):
        """Бронирование номера с заказом еды и уборки."""
        print("\n--- Начало комплексного бронирования номера ---")
        if self._room_booking.check_availability(room_type):
            self._room_booking.book_room(room_number)
            self._restaurant.order_food(room_number, food_order)
            self._cleaning.schedule_cleaning(room_number, cleaning_date)
            print("--- Комплексное бронирование номера завершено ---\n")
        else:
            print(f"Извините, номера типа '{room_type}' недоступны.\n")

    def organize_event(self, event_room: str, equipment: list, guest_rooms: list):
        """Организация мероприятия с бронированием номеров для гостей."""
        print(f"\n--- Начало организации мероприятия в '{event_room}' ---")
        self._event_management.book_conference_room(event_room)
        self._event_management.order_equipment(equipment)
        for room_number in guest_rooms:
            self._room_booking.book_room(room_number)
        print("--- Организация мероприятия завершена ---\n")

    def book_restaurant_with_taxi(self, table_number: int, address: str, time: str):
        """Бронирование стола в ресторане с вызовом такси."""
        print("\n--- Начало бронирования стола с такси ---")
        self._restaurant.book_table(table_number)
        self._taxi.order_taxi(address, time)
        print("--- Бронирование стола с такси завершено ---\n")


    def cancel_all_bookings(self, room_number: int, table_number: int, event_room: str):
        """Отмена всех бронирований."""
        print("\n--- Начало отмены всех бронирований ---")
        self._room_booking.cancel_booking(room_number)
        self._restaurant.cancel_table_booking(table_number)
        self._event_management.cancel_event_booking(event_room)
        print("--- Все бронирования отменены ---\n")

    def request_on_demand_cleaning(self, room_number: int):
        """Запрос уборки по требованию."""
        print(f"\n--- Запрос срочной уборки для номера {room_number} ---")
        self._cleaning.request_immediate_cleaning(room_number)
        print("--- Запрос на уборку выполнен ---\n")


if __name__ == "__main__":
    print("="*40)
    print("Демонстрация работы паттерна 'Фасад'")
    print("="*40)

    hotel_facade = HotelFacade()

    hotel_facade.book_room_with_services(
        room_number=101,
        room_type="Люкс",
        food_order=["Паста", "Сок"],
        cleaning_date="2025-11-15"
    )

    hotel_facade.organize_event(
        event_room="Конгресс-холл",
        equipment=["Проектор", "Микрофон"],
        guest_rooms=[201, 202, 203]
    )

    hotel_facade.book_restaurant_with_taxi(
        table_number=5,
        address="ул. Центральная, 1",
        time="20:00"
    )

    hotel_facade.request_on_demand_cleaning(room_number=101)
    hotel_facade.cancel_all_bookings(
        room_number=101,
        table_number=5,
        event_room="Конгресс-холл"
    )