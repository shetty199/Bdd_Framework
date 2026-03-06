Feature: Website Validation

  Scenario Outline: Open website and validate title
    When user opens "<website>"
    Then title should contain "<expected_title>"

    Examples:
      | website                  | expected_title |
      | https://www.google.com   | Google         |
      | https://www.bing.com     | Bing           |
      | https://www.firefox.com  | firefox        |
