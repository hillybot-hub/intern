import json
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

with open('config.json', 'r') as f:
    config = json.load(f)

URL = config['url']
USER_DATA = config['user_data']
HEADLESS = config.get('headless', False)

def setup_driver():
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.binary_location = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    service = Service('./chromedriver-mac-arm64/chromedriver')
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def automate_signup():
    driver = setup_driver()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(URL)
        print("Navigated to registration page.")

        checkbox = wait.until(EC.element_to_be_clickable((By.ID, "remember")))
        if not checkbox.is_selected():
            checkbox.click()
        print("Agreement checkbox checked.")

        continue_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Continue')]")))
        continue_button.click()
        print("Clicked Continue button.")

        time.sleep(3)  # Adjust as needed

        try:
            first_name = wait.until(EC.element_to_be_clickable((By.ID, "first_name")))
            first_name.send_keys(USER_DATA.get("first_name", ""))

            last_name = driver.find_element(By.ID, "last_name")
            last_name.send_keys(USER_DATA.get("last_name", ""))

            email = driver.find_element(By.ID, "email")
            email.send_keys(USER_DATA.get("email", ""))

            phone = driver.find_element(By.ID, "phone")
            phone.send_keys(USER_DATA.get("phone", ""))

            password = driver.find_element(By.ID, "password")
            password.send_keys(USER_DATA.get("password", ""))

            confirm_password = driver.find_element(By.ID, "confirm_password")
            confirm_password.send_keys(USER_DATA.get("confirm_password", ""))

            print("Page 1 filled.")

            next_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
            next_button.click()
            print("Clicked Next after page 1.")

            time.sleep(2)
            otp_field = wait.until(EC.element_to_be_clickable((By.ID, "otp")))
            otp = input("Enter the OTP received in your email: ")
            otp_field.send_keys(otp)
            print("OTP entered.")

            otp_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Verify') or contains(text(), 'Continue')]")
            otp_button.click()
            print("OTP verified.")

            time.sleep(2)
            agency_name = wait.until(EC.element_to_be_clickable((By.ID, "agency_name")))
            agency_name.send_keys(USER_DATA.get("agency_name", ""))

            role = driver.find_element(By.ID, "role_in_agency")
            role.send_keys(USER_DATA.get("role_in_agency", ""))

            agency_email = driver.find_element(By.ID, "agency_email")
            agency_email.send_keys(USER_DATA.get("agency_email", ""))

            website = driver.find_element(By.ID, "website")
            website.send_keys(USER_DATA.get("website", ""))

            address = driver.find_element(By.ID, "address")
            address.send_keys(USER_DATA.get("address", ""))

            from selenium.webdriver.support.ui import Select
            region_select = Select(driver.find_element(By.ID, "region_of_operation"))
            for region in USER_DATA.get("region_of_operation", []):
                region_select.select_by_visible_text(region)

            print("Page 2 filled.")

            next_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
            next_button.click()
            print("Clicked Next after page 2.")

            time.sleep(2)
            experience_select = Select(wait.until(EC.element_to_be_clickable((By.ID, "years_of_experience"))))
            experience_select.select_by_visible_text(USER_DATA.get("years_of_experience", ""))

            students = driver.find_element(By.ID, "students_recruited_annually")
            students.send_keys(USER_DATA.get("students_recruited_annually", ""))

            focus_area = driver.find_element(By.ID, "focus_area")
            focus_area.send_keys(USER_DATA.get("focus_area", ""))

            success_metrics = driver.find_element(By.ID, "success_metrics")
            success_metrics.send_keys(USER_DATA.get("success_metrics", ""))

            for service in USER_DATA.get("services_provided", []):
                checkbox = driver.find_element(By.XPATH, f"//input[@type='checkbox' and following-sibling::label[contains(text(), '{service}')]]")
                if not checkbox.is_selected():
                    checkbox.click()

            print("Page 3 filled.")

            next_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Next')]")
            next_button.click()
            print("Clicked Next after page 3.")

            time.sleep(2)
            reg_number = wait.until(EC.element_to_be_clickable((By.ID, "business_registration_number")))
            reg_number.send_keys(USER_DATA.get("business_registration_number", ""))

            countries_select = Select(driver.find_element(By.ID, "preferred_countries"))
            for country in USER_DATA.get("preferred_countries", []):
                countries_select.select_by_visible_text(country)

            for inst_type in USER_DATA.get("preferred_institution_types", []):
                checkbox = driver.find_element(By.XPATH, f"//input[@type='checkbox' and following-sibling::label[contains(text(), '{inst_type}')]]")
                if not checkbox.is_selected():
                    checkbox.click()

            certification = driver.find_element(By.ID, "certification_details")
            certification.send_keys(USER_DATA.get("certification_details", ""))

            for i, file_path in enumerate(USER_DATA.get("business_documents", [])):
                file_input = driver.find_element(By.XPATH, f"(//input[@type='file'])[{i+1}]")
                file_input.send_keys(file_path)

            print("Page 4 filled.")

            submit_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Submit')]")
            submit_button.click()
            print("Form submitted.")

            time.sleep(5)
            print("Signup process completed. Check for success message.")

        except Exception as e:
            print(f"Error during form filling: {e}")
            print("Please inspect the form elements and update the selectors accordingly.")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        driver.quit()

if __name__ == "__main__":
    automate_signup()
