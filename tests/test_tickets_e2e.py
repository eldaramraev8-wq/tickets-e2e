from pathlib import Path
from playwright.sync_api import Page, expect

PAGE_URL = Path("index.html").resolve().as_uri()


def fill_form(page: Page, name: str, qty: str):
    page.get_by_label("Имя зрителя:").fill(name)
    page.get_by_label("Количество билетов:").fill(qty)


def test_successful_standard_order(page: Page):
    page.goto(PAGE_URL)
    fill_form(page, "Алия", "2")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_have_text("Билеты оформлены на: Алия. К оплате: 3000 тг.")


def test_vip_ticket_pricing(page: Page):
    page.goto(PAGE_URL)
    page.get_by_label("Тип билета:").select_option("vip")
    fill_form(page, "Дамир", "2")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_contain_text("6000 тг.")


def test_empty_name_shows_error(page: Page):
    page.goto(PAGE_URL)
    fill_form(page, "", "1")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_contain_text("Ошибка")
    expect(receipt).not_to_contain_text("Билеты оформлены")


def test_negative_or_zero_quantity_shows_error(page: Page):
    page.goto(PAGE_URL)
    fill_form(page, "Тимур", "-3")
    page.get_by_role("button", name="Купить билеты").click()

    receipt = page.locator("#receipt")
    expect(receipt).to_be_visible()
    expect(receipt).to_contain_text("Ошибка")
