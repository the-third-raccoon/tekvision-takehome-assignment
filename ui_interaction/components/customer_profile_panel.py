from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_panel import BasePanel
from ui_interaction.components.button import Button
from ui_interaction.components.recent_transactions import RecentTransactions
from ui_interaction.components.account_history import AccountHistory
from utils.assertions import assert_by_value

class CustomerProfilePanel(BasePanel):
    def __init__(self, ui, selector, name, eyebrow, heading):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.EYEBROW = (By.CSS_SELECTOR, f'{selector} p.eyebrow')
        self.locators.HEADING = (By.CSS_SELECTOR, f'{selector} h2')
        self.locators.CUSTOMER_NAME = (By.XPATH, '//span[contains(normalize-space(), "Customer Name")]/following-sibling::strong')
        self.locators.ACCOUNT_NUMBER = (By.XPATH, '//span[contains(normalize-space(), "Account Number")]/following-sibling::strong')
        self.locators.CUSTOMER_TIER = (By.XPATH, '//span[contains(normalize-space(), "Customer Tier")]/following-sibling::strong')
        self.locators.ACCOUNT_STATUS = (By.XPATH, '//span[contains(normalize-space(), "Account Status")]/following-sibling::strong')
        self.locators.LAST_PAYMENT = (By.XPATH, '//span[contains(normalize-space(), "Last Payment")]/following-sibling::strong')
        self.locators.PREFERRED_LANGUAGE = (By.XPATH, '//span[contains(normalize-space(), "Preferred Language")]/following-sibling::strong')
        self.locators.UNAVAILABLE_TAG = (By.CSS_SELECTOR, '[data-testid="customer-profile-unavailable"]')
        self.locators.DETAIL_GRID = (By.CSS_SELECTOR, f'{selector} div.detail-grid')

        self.locators.ACCOUNT_HISTORY_BADGE = (By.XPATH, '//h3[contains(normalize-space(), "Account History")]/following-sibling::span')
        super().__init__(ui, name, eyebrow, heading)

        self.recent_transactions = RecentTransactions(ui, f'{selector} [data-testid="recent-transactions"]', 'Recent Transactions')
        self.account_history = AccountHistory(ui, f'{selector} [data-testid="account-history"]', 'Account History')

    def get_customer_name(self):
        return self._ui.get_text(self.locators.CUSTOMER_NAME)
    
    def get_account_number(self):
        return self._ui.get_text(self.locators.ACCOUNT_NUMBER)
    
    def get_customer_tier(self):
        return self._ui.get_text(self.locators.CUSTOMER_TIER)
    
    def get_account_status(self):
        return self._ui.get_text(self.locators.ACCOUNT_STATUS)
    
    def get_last_payment(self):
        return self._ui.get_text(self.locators.LAST_PAYMENT)
    
    def get_preferred_language(self):
        return self._ui.get_text(self.locators.PREFERRED_LANGUAGE)
    
    def get_account_history_badge(self):
        return self._ui.get_text(self.locators.ACCOUNT_HISTORY_BADGE)
    
    def is_unavailable(self):
        tag_displayed = self._ui.is_displayed(self.locators.UNAVAILABLE_TAG)
        info_displayed = self._ui.is_displayed(self.locators.DETAIL_GRID)
        return tag_displayed and not info_displayed
    
    def validate(self, customer_profile):
        if customer_profile is None:
            assert_by_value(self.is_unavailable(), True, self.validators.name, 'Is unavailable')
            return
        
        assert_by_value(self.is_unavailable(), False, self.validators.name, 'Is unavailable')
        assert_by_value(self.get_eyebrow(), 'IDENTITY', 'Customer profile panel', 'Eyebrow')
        assert_by_value(self.get_heading(), 'Customer Profile', 'Customer profile panel', 'Heading')
        assert_by_value(self.get_customer_name(), customer_profile['customerName'], 'Customer profile panel', 'Customer name')
        assert_by_value(self.get_account_number(), customer_profile['accountNumber'], 'Customer profile panel', 'Account number')
        assert_by_value(self.get_customer_tier(), customer_profile['customerTier'], 'Customer profile panel', 'Customer tier')
        assert_by_value(self.get_account_status(), customer_profile['accountStatus'], 'Customer profile panel', 'Account status')
        assert_by_value(self.get_last_payment(), customer_profile['lastPaymentDate'], 'Customer profile panel', 'Last payment')
        assert_by_value(self.get_preferred_language(), customer_profile['preferredLanguage'], 'Customer profile panel', 'Preferred language')

        self.recent_transactions.validate(customer_profile['recentTransactions'], f"{len(customer_profile['recentTransactions'])} items")
        self.account_history.validate(customer_profile['accountHistoryNotes'], f"{len(customer_profile['accountHistoryNotes'])} notes")