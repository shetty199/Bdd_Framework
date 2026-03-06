Feature: Google Search

  Scenario: Open Google and verify title
    When user opens Google homepage
    Then title should contain Google

  Scenario: Open Google and verify URL
    When user opens Google homepage
    Then url should contain Google
    