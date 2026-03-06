from behave import when, then

@when('user opens "{website}"')
def open_website(context, website):
    context.driver.get(website)

@then('title should contain "{expected_title}"')
def verify_title(context, expected_title):
    assert expected_title.lower() in context.driver.title.lower()