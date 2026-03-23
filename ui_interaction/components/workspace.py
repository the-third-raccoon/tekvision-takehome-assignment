from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_component import BaseComponent
from ui_interaction.components.card import Card
from ui_interaction.components.button import Button
from ui_interaction.components.interaction_information_panel import InteractionInformationPanel
from ui_interaction.components.customer_profile_panel import CustomerProfilePanel
from utils.assertions import assert_by_value
from utils.constants import WorkspaceTab

class Workspace(BaseComponent):
    def __init__(self, ui, selector, name):
        locked_body = f'{selector} [data-testid="workspace-gated"]'
        
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        super().__init__(ui, name)

        self.locked_card = Card(ui, f'{locked_body} div.workspace-locked-card', 'Locked card', 'WORKSPACE LOCKED', 'Accept the chat to open desktop panels')
        self.interaction_information_button = Button(ui, f'{selector} [data-testid="tab-interaction-information"]', 'Interaction information button', 'Interaction Information')
        self.customer_profile_button = Button(ui, f'{selector} [data-testid="tab-customer-profile"]', 'Customer profile button', 'Customer Profile')
        self.interaction_information_panel = InteractionInformationPanel(ui, f'{selector} [data-testid="interaction-information"]', 'Interaction information panel', 'SESSION CONTEXT', 'Interaction Information')
        self.customer_profile_panel = CustomerProfilePanel(ui, f'{selector} [data-testid="customer-profile"]', 'Customer profile panel', 'IDENTITY', 'Customer Profile')
    
    def validate(self, is_chat_accepted, workspace_tab, interaction_information, transcript, customer_profile):
        if is_chat_accepted:
            assert_by_value(self.locked_card.is_displayed(), False, 'Locked card', 'Is present')
            if workspace_tab == WorkspaceTab.INTERACTION_INFORMATION:
                assert_by_value(self.interaction_information_panel.is_displayed(), True, 'Interaction information panel', 'Is present')
                assert_by_value(self.customer_profile_panel.is_displayed(), False, 'Customer profile panel', 'Is present')
                self.interaction_information_panel.validate(interaction_information)
            else:
                assert_by_value(self.customer_profile_panel.is_displayed(), True, 'Customer profile panel', 'Is present')
                assert_by_value(self.interaction_information_panel.is_displayed(), False, 'Interaction information panel', 'Is present')
                self.customer_profile_panel.validate(customer_profile)
        else:
            assert_by_value(self.locked_card.is_displayed(), True, 'Locked card', 'Is present')
            assert_by_value(self.interaction_information_panel.is_displayed(), False, 'Interaction information panel', 'Is present')
            assert_by_value(self.customer_profile_panel.is_displayed(), False, 'Customer profile panel', 'Is present')
            self.locked_card.validate('Interaction Information and Customer Profile will appear after the incoming chat is accepted.')