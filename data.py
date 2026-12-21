from dataclasses import dataclass, field


BASE_URL = "https://qa-desk.education-services.ru/api"
REQUEST_TIMEOUT = 10
TEST_EMAIL_DOMAIN = "example.com"

LISTING_DATA = {
    "name": "Учебное объявление",
    "category": "Хобби",
    "condition": "Новое",
    "city": "Москва",
    "description": "Временное объявление для автотеста",
    "price": 100,
}
EDITED_PRICE = 200
EDITED_LISTING_DATA = {
    **LISTING_DATA,
    "price": EDITED_PRICE,
    "img1": "null",
    "img2": "null",
    "img3": "null",
}
EMAIL_IN_USE = "Почта уже используется"
EDIT_DENIED = "Оффер не найден или у вас нет прав на его редактирование"
LISTING_DELETED = "Объявление удалено успешно"


@dataclass(frozen=True)
class Account:
    user_id: int
    credentials: dict = field(repr=False)
    token: str = field(repr=False)
