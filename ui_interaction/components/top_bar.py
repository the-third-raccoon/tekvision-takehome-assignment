from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_panel import BasePanel
from utils.assertions import assert_by_value

class TopBar(BasePanel):
    def __init__(self, ui, selector, name, eyebrow, heading):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.EYEBROW = (By.CSS_SELECTOR, f'{selector} p.eyebrow')
        self.locators.HEADING = (By.CSS_SELECTOR, f'{selector} h1')
        self.locators.CONNECTION_STATUS_BADGE = (By.CSS_SELECTOR, f'{selector} [data-testid="connection-status"]')
        self.locators.AGENT_STATUS_SELECT = (By.CSS_SELECTOR, f'{selector} [data-testid="agent-status-select"]')
        super().__init__(ui, name, eyebrow, heading)
    
    def get_connection_status(self):
        return self._ui.get_text(self.locators.CONNECTION_STATUS_BADGE)
    
    def get_agent_status(self):
        return self._ui.get_selected_option_text(self.locators.AGENT_STATUS_SELECT)

    def set_agent_status(self, status):
        self._ui.select_by_text(self.locators.AGENT_STATUS_SELECT, status)
    
    def validate(self, agent_status, connection_status):
        super().validate()
        assert_by_value(self.get_agent_status(), agent_status, self.validators.name, 'Agent status')
        assert_by_value(self.get_connection_status(), connection_status, self.validators.name, 'Connection status')