from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_panel import BasePanel
from ui_interaction.ui_interaction import UIInteraction
from utils.assertions import assert_by_value

class Card(BasePanel):
    def __init__(self, ui, selector, name, eyebrow, heading):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.EYEBROW = (By.CSS_SELECTOR, f'{selector} p.eyebrow')
        self.locators.HEADING = (By.CSS_SELECTOR, f'{selector} h3')
        self.locators.TEXT = (By.CSS_SELECTOR, f'{selector} p:not([class])')
        super().__init__(ui, name, eyebrow, heading)

    def get_text(self):
        return self._ui.get_text(self.locators.TEXT)
    
    def validate(self, text):
        super().validate()
        assert_by_value(self.get_text(), text, self.validators.name, 'Text')