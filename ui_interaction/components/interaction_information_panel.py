from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_panel import BasePanel
from utils.assertions import assert_by_value

class InteractionInformationPanel(BasePanel):
    def __init__(self, ui, selector, name, eyebrow, heading):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.EYEBROW = (By.CSS_SELECTOR, f'{selector} p.eyebrow')
        self.locators.HEADING = (By.CSS_SELECTOR, f'{selector} h2')
        self.locators.INTERACTION_ID = (By.XPATH, '//span[contains(normalize-space(), "Interaction ID")]/following-sibling::strong')
        self.locators.CHANNEL = (By.XPATH, '//span[contains(normalize-space(), "Channel")]/following-sibling::strong')
        self.locators.AUTHENTICATION = (By.XPATH, '//span[contains(normalize-space(), "Authentication")]/following-sibling::strong')
        self.locators.ACCOUNT_NUMBER = (By.XPATH, '//span[contains(normalize-space(), "Account Number")]/following-sibling::strong')
        self.locators.JOURNEY = (By.XPATH, '//span[contains(normalize-space(), "Journey")]/following-sibling::strong')
        self.locators.QUEUE = (By.XPATH, '//span[contains(normalize-space(), "Queue")]/following-sibling::strong')
        self.locators.DESKTOP_STATUS = (By.XPATH, '//span[contains(normalize-space(), "Desktop Status")]/following-sibling::strong')
        self.locators.START_TIME = (By.XPATH, '//span[contains(normalize-space(), "Start Time")]/following-sibling::strong')
        super().__init__(ui, name, eyebrow, heading)
    
    def get_interaction_id(self):
        return self._ui.get_text(self.locators.INTERACTION_ID)
    
    def get_channel(self):
        return self._ui.get_text(self.locators.CHANNEL)
    
    def get_authentication(self):
        return self._ui.get_text(self.locators.AUTHENTICATION)
    
    def get_account_number(self):
        return self._ui.get_text(self.locators.ACCOUNT_NUMBER)
    
    def get_journey(self):
        return self._ui.get_text(self.locators.JOURNEY)
    
    def get_queue(self):
        return self._ui.get_text(self.locators.QUEUE)
    
    def get_desktop_status(self):
        return self._ui.get_text(self.locators.DESKTOP_STATUS)
    
    def get_start_time(self):
        return self._ui.get_text(self.locators.START_TIME)
    
    def validate(self, interaction_information):
        super().validate()
        assert_by_value(self.get_interaction_id(), interaction_information['interactionId'], self.validators.name, 'Interaction ID')
        assert_by_value(self.get_channel(), interaction_information['channel'], self.validators.name, 'Channel')
        assert_by_value(self.get_authentication(), interaction_information['authenticationStatus'], self.validators.name, 'Authentication')
        if interaction_information['customerAccountNumber'] == '':
            assert_by_value(self.get_account_number(), '-', self.validators.name, 'Account information')
        else:
            assert_by_value(self.get_account_number(), interaction_information['customerAccountNumber'], self.validators.name, 'Account information')
        assert_by_value(self.get_journey(), interaction_information['journeyName'], self.validators.name, 'Journey')
        assert_by_value(self.get_queue(), interaction_information['queueName'], self.validators.name, 'Queue')
        assert_by_value(self.get_desktop_status(), interaction_information['agentDesktopStatus'], self.validators.name, 'Desktop status')
        assert_by_value(self.get_start_time(), interaction_information['startTime'], self.validators.name, 'Start time')