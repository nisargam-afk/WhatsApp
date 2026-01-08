# import pytest
# from selenium import webdriver

# @pytest.fixture
# def driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     driver = webdriver.Chrome(options=options)
#     yield driver
#     driver.quit()

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def driver():
    # Setup: Initialize the Chrome driver
    # We use 'webdriver.Chrome' instead of 'driver.Chrome'
    service = Service(ChromeDriverManager().install())
    my_driver = webdriver.Chrome(service=service)
    
    my_driver.maximize_window()
    my_driver.implicitly_wait(10)
    
    yield my_driver  # This provides the driver to your tests
    
    # Teardown: Close the browser after the test
    my_driver.quit()