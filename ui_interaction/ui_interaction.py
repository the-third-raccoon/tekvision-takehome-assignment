from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from enum import Enum
import time

class UIInteraction:
    def __init__(self, webdriver):
        self.webdriver = webdriver
        self.wait = WebDriverWait(webdriver, 5)
        self.fast_wait = WebDriverWait(webdriver, 0.5)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
    
    def send_keys(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)
    
    def send_keys_combination(self, locator, *keys):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        actions = ActionChains(self.webdriver)
        actions.click(element)
        for key in keys[:-1]:
            actions.key_down(key)
        
        actions.send_keys(key[-1])

        for key in reversed(keys[:-1]):
            actions.key_up(key)
        
        actions.perform()

    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text
    
    def select_by_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        Select(element).select_by_visible_text(text)
    
    def get_selected_option_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return Select(element).first_selected_option.text
    
    def is_disabled(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator)).get_attribute('disabled') is not None

    def get_all_elements(self, locator):
        # Note: 
        #   - This function assumes that all elements are loaded at once.
        #   - This function is not compatible with a webpage that uses lazy loading. 
        self.wait.until(EC.presence_of_element_located(locator))
        return self.webdriver.find_elements(*locator)
    
    def get_count_elements(self, locator, count):
        self.wait.until(lambda driver: len(driver.find_elements(*locator)) >= count)
        return self.webdriver.find_elements(*locator)

    def is_displayed(self, locator):
        try:
            self.fast_wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False