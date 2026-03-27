

from utilities import  test_data

class BookingPage:
    def __init__(self, page):
        self.page = page

    def navigate_to(self):
        self.page.goto(test_data.base_url)
    def departure_destination(self, departure, destination):
        self.page.locator(test_data.booking.departure_city).select_option(label=departure)
        self.page.locator(test_data.booking.destination_city).select_option(label=destination)

    def click_find_flights(self):
        self.page.click(test_data.booking.find_flights)

    def click_choose_flight(self):
        self.page.click("(//input[@value='Choose This Flight'])[1]")

    def click_purchase_flight(self):
        self.page.click(test_data.booking.purchase_flight)

    def select_cc_type(self, cc_type):
        self.page.locator(test_data.booking.cc_type).select_option(label=cc_type)

    def enter_booking_details(self, name, address, city, state, zip_code,
                              cc_num, month, year, name_on_card, cc_type):
        locators = {
            test_data.booking.name: name,
            test_data.booking.address: address,
            test_data.booking.city: city,
            test_data.booking.state: state,
            test_data.booking.zip: zip_code,
            test_data.booking.cc_num: cc_num,
            test_data.booking.month: month,
            test_data.booking.year: year,
            test_data.booking.name_on_card: name_on_card,
            test_data.booking.cc_type: cc_type
        }

        for locator, value in locators.items():
            if locator == test_data.booking.cc_type:
                self.select_cc_type(value)
                continue
            self.page.locator(locator).fill(value)

    def book(self,departure, destination, name, address, city, state, zip_code,
                              cc_num, month, year, name_on_card, cc_type):
        self.departure_destination(departure, destination)
        self.click_find_flights()
        self.click_choose_flight()

        self.enter_booking_details(name, address, city, state, zip_code,
                                   cc_num, month, year, name_on_card, cc_type)
        self.click_purchase_flight()

    def get_ty_purchase(self):
        return self.page.text_content(test_data.booking.thank_you_purchase)











