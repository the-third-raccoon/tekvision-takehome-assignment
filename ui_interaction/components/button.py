from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_component import BaseComponent
from ui_interaction.ui_interaction import UIInteraction
from utils.assertions import assert_by_value

class Button(BaseComponent):
    def __init__(self, ui, selector, name, text, by=By.CSS_SELECTOR):
        self.locators = SimpleNamespace()
        self.locators.SELF = (by, selector)
        super().__init__(ui, name)
        self.validators.text = text
    
    def click(self):
        self._ui.click(self.locators.SELF)
    
    def is_disabled(self):
        return self._ui.is_disabled(self.locators.SELF)

    def get_text(self):
        return self._ui.get_text(self.locators.SELF)
    
    def validate(self):
        assert_by_value(self.get_text(), self.validators.text, self.validators.name, 'Text')