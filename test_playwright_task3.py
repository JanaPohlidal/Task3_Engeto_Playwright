import pytest
from playwright.sync_api import Page, expect

def test_homepage_has_title(page: Page):
    page.goto("https://www.zsbos9.cz/")
   
    # Assert - has title
    expect(page).to_have_title("Úvodní stránka - ZŠ Bosonožská 9")


def test_upper_menu_exists(page: Page):
    page.goto("https://www.zsbos9.cz/")
   
    # Locate the header
    header = page.locator("div.js-navbar")
   
    # Assert - header is visible
    expect(header).to_be_visible()


def test_navigate_to_aktuality(page: Page):
    page.goto("https://www.zsbos9.cz/")

    # Locate the link
    link = page.get_by_role("navigation").get_by_role("link", name="Aktuality")
   
    # Click on it
    link.click()

    # Assert - correct URL
    expect(page).to_have_url("https://www.zsbos9.cz/aktuality")
   
    # Assert - has title
    expect(page).to_have_title("Aktuality - ZŠ Bosonožská 9")


def test_search(page: Page):
    page.goto("https://www.zsbos9.cz/")

    # Open search
    search_button = page.get_by_title("Otevřít vyhledávání")
    search_button.click()

    # Search
    search_input = page.locator("#vyhledavani")
    search_input.fill("školní řád")
    page.keyboard.press("Enter")

    # Assert - correct URL
    expect(page).to_have_url("https://www.zsbos9.cz/vyhledavani?q=%C5%A1koln%C3%AD+%C5%99%C3%A1d")
   
    # Assert - correct page
    expect(page.get_by_role("heading", name="Výsledky vyhledávání", exact=True)).to_be_visible()