Feature: WhatsApp Login Validation

  Scenario: Validate phone number error for Indonesia
    Given I open the Chrome browser
    When I search for WhatsApp and click the first link
    And I click on the login button and switch to the web app
    And I select Indonesia and click next
    Then I should see a message saying "valid phone number is required"