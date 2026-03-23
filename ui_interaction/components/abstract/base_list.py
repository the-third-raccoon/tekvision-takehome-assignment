from selenium.webdriver.common.by import By
from ui_interaction.components.abstract.base_component import BaseComponent
from ui_interaction.ui_interaction import UIInteraction
from utils.assertions import assert_by_value
from abc import ABC, abstractmethod
from ui_interaction.components.button import Button

class BaseList(BaseComponent):
    def __init__(self, ui, name, page_size, next_button, previous_button):
        super().__init__(ui, name)
        self._validate_required_attrs(self.locators, 'ELEMENT')
        self._validate_required_attrs(self.locators, 'PAGE_COUNT')
        self._validate_required_attrs(self.locators, 'BADGE')

        self.page_size = page_size
        self.next_button = Button(ui, next_button, 'Next button', 'Next', by=By.XPATH)
        self.previous_button = Button(ui, previous_button, 'Previous button', 'Previous', by=By.XPATH)
    
    @abstractmethod
    def get_elements(self):
        pass
    
    def get_page_count(self):
        if self._ui.is_displayed(self.locators.PAGE_COUNT):
            return self._ui.get_text(self.locators.PAGE_COUNT)
        return None
    
    def get_badge(self):
        return self._ui.get_text(self.locators.BADGE)
    
    def validate(self, expected_elements, expected_badge, is_match_element):
        assert_by_value(self.get_badge(), expected_badge, self.validators.name, 'Badge')

        total_pages = (len(expected_elements) + self.page_size - 1) // self.page_size
        
        # Forward (next)
        current_page = 1
        while True:
            self._validate_page(expected_elements, current_page, self.page_size, is_match_element)

            page_count = self.get_page_count()
            if page_count is not None:
                assert_by_value(page_count, f'Page {current_page} of {total_pages}', self.validators.name, 'Page count')

            if self.next_button.is_displayed() and not self.next_button.is_disabled():
                self.next_button.click()
                current_page += 1
            else:
                break
        
        # Backward (previous)
        while True:
            if self.previous_button.is_displayed() and not self.previous_button.is_disabled():
                self.previous_button.click()
                current_page -= 1

                assert_by_value(self.get_page_count(), f'Page {current_page} of {total_pages}', self.validators.name, 'Page count')

                self._validate_page(expected_elements, current_page, self.page_size, is_match_element)        
            else:
                break

    def _validate_page(self, expected_elements, current_page, page_size, is_match_element):
        elements = self.get_elements()
        expected_count = min(self.page_size, len(expected_elements) - (current_page - 1) * self.page_size)
        assert_by_value(len(elements), expected_count, f'{self.validators.name} {current_page}', 'Number of elements')

        for index, element in enumerate(elements):
            expected_index = (current_page - 1) * self.page_size + index
            assert 0 <= expected_index < len(expected_elements), f"{self.validators.name} {expected_index}: Index exceeded max of {len(expected_elements)}." 

            expected_element = expected_elements[expected_index]
            is_match_element(element, expected_element, expected_index)
        
        return len(elements)