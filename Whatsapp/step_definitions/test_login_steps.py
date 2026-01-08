from pytest_bdd import scenarios, given, when, then
from actions.login_actions import LoginActions

scenarios('../features/login.feature')

@given("I open the Chrome browser")
def open_browser(driver):
    driver.get("https://www.google.com")

@when("I search for WhatsApp and click the first link")
def step_search(driver):
    action = LoginActions(driver)
    action.search_and_open_whatsapp()

@when("I click on the login button and switch to the web app")
def step_login_nav(driver):
    action = LoginActions(driver)
    action.navigate_to_web_app()

@when("I select Indonesia and click next")
def step_trigger(driver):
    action = LoginActions(driver)
    action.trigger_indonesia_error()

@then('I should see a message saying "valid phone number is required"')
def step_verify(driver):
    action = LoginActions(driver)
    assert action.verify_error()
