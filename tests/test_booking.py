import pytest

from pages.booking_page import BookingPage


@pytest.fixture
def booking_setup(page):
    booking_page = BookingPage(page)
    booking_page.navigate_to()
    yield booking_page

def test_valid_booking(booking_setup):
    details = ["Testing name", "address", "city", "state", "44123",
               "1234567812345678", "12", "2027", "Testing name", "American Express"]
    departure =  "San Diego"
    destination = "Berlin"

    booking_setup.book(departure, destination, details[0], details[1], details[2], details[3], details[4],
                       details[5], details[6], details[7], details[8], details[9])

    thank_you_message = booking_setup.get_ty_purchase().strip()
    assert thank_you_message == "Thank you for your purchase today!"





