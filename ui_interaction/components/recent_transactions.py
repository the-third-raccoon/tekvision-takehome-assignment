from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_list import BaseList
from utils.assertions import assert_by_value

class RecentTransactions(BaseList):
    class Transaction:
        def __init__(self, element):
            self.element = element
            self.locators = SimpleNamespace()
            self.locators.DATE = (By.XPATH, './span[1]')
            self.locators.DESCRIPTION = (By.XPATH, './span[2]')
            self.locators.AMOUNT = (By.XPATH, './strong[1]')
        
        def get_date(self):
            return self.element.find_element(*self.locators.DATE).text
        
        def get_description(self):
            return self.element.find_element(*self.locators.DESCRIPTION).text
        
        def get_amount(self):
            return self.element.find_element(*self.locators.AMOUNT).text

    def __init__(self, ui, selector, name):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.BADGE = (By.XPATH, f'//h3[contains(normalize-space(), "{name}")]/following-sibling::span')
        self.locators.ELEMENT = (By.CSS_SELECTOR, f"{selector} [data-testid^='transaction-row-']")
        self.locators.PAGE_COUNT = (By.CSS_SELECTOR, f'[data-testid="recent-transactions-pagination"] span')
        super().__init__(ui, name, 10, '//*[@data-testid="recent-transactions-pagination"]//*[normalize-space()="Next"]', '//*[@data-testid="recent-transactions-pagination"]//*[normalize-space()="Previous"]')
    
    def get_elements(self):
        elements = self._ui.get_all_elements(self.locators.ELEMENT) or []
        transactions = [self.Transaction(element) for element in elements]

        return transactions
    
    def validate(self, expected_elements, expected_badge):
        super().validate(expected_elements, expected_badge, self._validate_element)
    
    def _validate_element(self, recent_transaction, expected_recent_transaction, expected_index):
        date = recent_transaction.get_date()
        description = recent_transaction.get_description()
        amount = recent_transaction.get_amount()

        expected_description = expected_recent_transaction['description']
        is_description_match = (description == expected_description) or (len(description) == 60 and expected_description.startswith(description))

        assert_by_value(date, expected_recent_transaction['date'], f'Transaction {expected_index}', 'Date')
        assert_by_value(is_description_match, True, f'Transaction {expected_index}', 'Description')
        assert_by_value(amount, expected_recent_transaction['amount'], f'Transaction {expected_index}', 'Amount')
    