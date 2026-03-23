from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_list import BaseList
from utils.assertions import assert_by_value

class AccountHistory(BaseList):
    class Note:
        def __init__(self, element):
            self.element = element
        
        def get_text(self):
            return self.element.text

    def __init__(self, ui, selector, name):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.BADGE = (By.XPATH, f'//h3[contains(normalize-space(), "{name}")]/following-sibling::span')
        self.locators.ELEMENT = (By.CSS_SELECTOR, f"{selector} [data-testid^='history-note-']")
        self.locators.PAGE_COUNT = (By.CSS_SELECTOR, f'[data-testid="account-history-pagination"] span')
        super().__init__(ui, name, 5, '//*[@data-testid="account-history-pagination"]//*[normalize-space()="Next"]', '//*[@data-testid="account-history-pagination"]//*[normalize-space()="Previous"]')
    
    def get_elements(self):
        elements = self._ui.get_all_elements(self.locators.ELEMENT) or []
        notes = [self.Note(element) for element in elements]

        return notes
    
    def validate(self, expected_elements, expected_badge):
        super().validate(expected_elements, expected_badge, self._validate_element)
    
    def _validate_element(self, note, expected_text, expected_index):
        text = note.get_text()
        is_text_match = (text == expected_text) or (len(text) == 60 and expected_text.startswith(text))
        assert_by_value(is_text_match, True, f'Note {expected_index}', 'Text')
    