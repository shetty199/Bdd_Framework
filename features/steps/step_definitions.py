from behave import when, then

@when('user opens Google homepage')
def open_google(context):
    context.driver.get("https://www.google.com")

@then('title should contain Google')
def verify_title(context):
    assert "Google" in context.driver.title

@then('url should contain Google')
def verify_url(context):
    assert "google" in context.driver.current_url.lower()