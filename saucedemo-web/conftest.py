from selenium.webdriver.common.bidi import browser
from selenium.webdriver.common import actions
import pytest
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="chrome, firefox, or edge")
    parser.addoption("--headless", action="store_true", default=False)


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        if headless:
            options.add_argument("--headless=new")
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")     
        if headless:
            options.add_argument("-headless")
        options.set_preference("signon.rememberSignons", False)
        driver = webdriver.Firefox(options=options)

    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--window-size=1920,1080")
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)

    else:
        raise ValueError("Invalid browser name. Use chrome, firefox, or edge.")
    

    driver.implicitly_wait(5)
    yield driver
    driver.quit()