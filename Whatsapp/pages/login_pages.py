from selenium.webdriver.common.by import By

class WhatsAppLoginPage:
    # Google Search Phase
    SEARCH_BOX = (By.NAME, "q")
    WHATSAPP_SEARCH_RESULT = (By.XPATH, "//a[contains(@href, 'whatsapp.com')][1]")
    
    # WhatsApp Homepage Phase
    LOGIN_TOP_NAV = (By.XPATH, "//div[text()='Log in']")
    
    # WhatsApp Web Phase (These are inside the web app)
    COOKIE_ACCEPT_BUTTON = (By.XPATH, "//button[contains(., 'Accept') or contains(., 'Allow')]")
    LOGIN_TOP_NAV = (By.XPATH, "//a[contains(@href, 'web.whatsapp.com')] | //div[contains(text(), 'Log in')]")
    
    LINK_WITH_PHONE_BUTTON = (By.XPATH, "//div[@role='button'][contains(., 'Log in with phone number')]")
    
    # Selectors for the next steps
    # UPDATED: Targets the actual clickable container for the country selector
    COUNTRY_DROPDOWN = (By.XPATH, "//div[@role='button'][descendant::span[contains(text(), 'United States') or contains(text(), 'India')]]")
    
    # UPDATED: More robust way to find Indonesia in the list that pops up
    INDONESIA_OPTION = (By.XPATH, "//li//span[contains(text(), 'Indonesia')]")
    
    # UPDATED: Next button selector
    NEXT_BUTTON = (By.XPATH, "//button//div[text()='Next'] | //button[contains(., 'Next')]")
    
    # Validation Message
    ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'valid phone number is required')]")


