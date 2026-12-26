import re
from datetime import datetime, timedelta

from playwright.sync_api import expect


def _close_cookie_banner(page):
    cookie_button = page.get_by_role("button", name="да все привыкли")
    if cookie_button.count() > 0:
        cookie_button.click()


def test_successful_order(page):
    page.goto("https://qa-scooter.praktikum-services.ru/")
    _close_cookie_banner(page)

    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("* Имя").fill("Алексей")
    page.get_by_placeholder("* Фамилия").fill("Князев")
    page.get_by_placeholder("* Адрес: куда привезти заказ").fill("ул. Лесная, 10")

    page.get_by_placeholder("* Станция метро").fill("Сокольники")
    page.get_by_role("button", name="Сокольники").click()

    page.get_by_placeholder("* Телефон: на него позвонит курьер").fill("+79991234567")

    page.get_by_role("button", name="Далее").click()

    # Вариант 5: выбираем завтрашнюю дату
    tomorrow_day = str((datetime.now() + timedelta(days=1)).day)
    page.get_by_placeholder("* Когда привезти самокат").click()

    page.locator(
        ".react-datepicker__day:not(.react-datepicker__day--outside-month)"
    ).filter(has_text=re.compile(rf"^{tomorrow_day}$")).click()

    page.get_by_text("* Срок аренды", exact=True).click()
    page.get_by_text("сутки", exact=True).click()

    page.get_by_role("checkbox", name="чёрный жемчуг").check()

    page.get_by_role("button", name="Заказать").last.click()

    expect(page.get_by_text("Хотите оформить заказ?")).to_be_visible()

    # Клик по тексту «Да»
    page.get_by_text("Да", exact=True).click()

    expect(page.get_by_text("Заказ оформлен")).to_be_visible(timeout=10000)


def test_empty_required_field(page):
    page.goto("https://qa-scooter.praktikum-services.ru/")
    _close_cookie_banner(page)

    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("* Фамилия").fill("Князев")
    page.get_by_placeholder("* Адрес: куда привезти заказ").fill("ул. Лесная, 10")

    page.get_by_placeholder("* Станция метро").fill("Сокольники")
    page.get_by_role("button", name="Сокольники").click()

    page.get_by_placeholder("* Телефон: на него позвонит курьер").fill("+79991234567")

    page.get_by_role("button", name="Далее").click()

    expect(page.get_by_text("Введите корректное имя")).to_be_visible()


def test_invalid_phone_format(page):
    page.goto("https://qa-scooter.praktikum-services.ru/")
    _close_cookie_banner(page)

    page.get_by_role("button", name="Заказать").first.click()

    page.get_by_placeholder("* Имя").fill("Алексей")
    page.get_by_placeholder("* Фамилия").fill("Князев")
    page.get_by_placeholder("* Адрес: куда привезти заказ").fill("ул. Лесная, 10")

    page.get_by_placeholder("* Станция метро").fill("Сокольники")
    page.get_by_role("button", name="Сокольники").click()

    page.get_by_placeholder("* Телефон: на него позвонит курьер").fill("123")

    page.get_by_role("button", name="Далее").click()

    expect(page.get_by_text("Введите корректный номер")).to_be_visible()