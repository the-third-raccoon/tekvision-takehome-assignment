from ui_interaction.components.abstract.base_component import BaseComponent
from ui_interaction.ui_interaction import UIInteraction
from utils.assertions import assert_by_value

class BasePanel(BaseComponent):
    def __init__(self, ui, name, eyebrow, heading):
        super().__init__(ui, name)
        self.validators.eyebrow = eyebrow
        self.validators.heading = heading
        self._validate_required_attrs(self.locators, 'EYEBROW')
        self._validate_required_attrs(self.locators, 'HEADING')

    def get_eyebrow(self):
        return self._ui.get_text(self.locators.EYEBROW)
    
    def get_heading(self):
        return self._ui.get_text(self.locators.HEADING)
    
    def validate(self):
        assert_by_value(self.get_eyebrow(), self.validators.eyebrow, self.validators.name, 'Eyebrow')
        assert_by_value(self.get_heading(), self.validators.heading, self.validators.name, 'Heading')
