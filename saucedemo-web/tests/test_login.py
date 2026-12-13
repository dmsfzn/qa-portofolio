from selenium.webdriver.common.by import By

BASE_URL = "https://www.saucedemo.com"

def login(driver, username, password):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    
def test_login_success(driver):
    login(driver, "standard_user", "secret_sauce")
    assert "/inventory.html"in driver.current_url

def test_login_locked_out_user(driver):
    login(driver,"locked_out_user","secret_sauce")
    error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
    assert "locked out" in error.text