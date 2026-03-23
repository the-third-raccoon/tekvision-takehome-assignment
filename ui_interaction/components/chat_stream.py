from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from types import SimpleNamespace
from ui_interaction.components.abstract.base_component import BaseComponent
from ui_interaction.components.card import Card
from ui_interaction.components.button import Button
from utils.assertions import assert_by_value

class ChatStream(BaseComponent):
    class Message:
        def __init__(self, element):
            self.element = element
            self.locators = SimpleNamespace()
            self.locators.SENDER = (By.CSS_SELECTOR, "[data-testid^='transcript-sender-']")
            self.locators.TIMESTAMP = (By.CSS_SELECTOR, "[data-testid^='transcript-timestamp-']")
            self.locators.TEXT = (By.CSS_SELECTOR, "[data-testid^='transcript-text-']")
        
        # Notes:
        #   - Senders, timestamps, and texts are returned as lists
        #   - This is used to verify that only one sender, timestamp, and text field are present per message
        def get_senders(self):
            return self.element.find_elements(*self.locators.SENDER)
        
        def get_timestamps(self):
            return self.element.find_elements(*self.locators.TIMESTAMP)
        
        def get_texts(self):
            return self.element.find_elements(*self.locators.TEXT)

    def __init__(self, ui, selector, name):
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.MESSAGE = (By.CSS_SELECTOR, f"{selector} [data-testid^='transcript-message-']")
        self.locators.TEXTAREA = (By.CSS_SELECTOR, '[data-testid="agent-chat-input"]')
        super().__init__(ui, name)
        self.send_button = Button(ui, '[data-testid="agent-chat-send"]', 'Send button', 'Send')
    
    def get_messages(self, count):
        message_elements = self._ui.get_count_elements(self.locators.MESSAGE, count)
        messages = [self.Message(message_element) for message_element in message_elements]

        return messages
    
    def type_keys(self, text):
        self._ui.send_keys(self.locators.TEXTAREA, text)
    
    def type_newline(self):
        self._ui.send_keys_combination(self.locators.TEXTAREA, Keys.SHIFT, Keys.ENTER)

    def validate(self, transcript):
        messages = self.get_messages(len(transcript))
        assert_by_value(len(messages), len(transcript), 'Chat stream', 'Stream length')

        for i, message in enumerate(messages):
            sender = message.get_senders()
            timestamp = message.get_timestamps()
            text = message.get_texts()

            assert_by_value(len(sender), 1, f'Message {i}', 'Number of senders')
            assert_by_value(len(timestamp), 1, f'Message {i}', 'Number of timestamps')
            assert_by_value(len(text), 1, f'Message {i}', 'Number of texts')

            assert_by_value(sender[0].text, transcript[i]['sender'], f'Message {i}', 'Sender')
            # When sending messages, the timestamp of the sent message and the echo are not known and cannot be validated
            if transcript[i]['timestamp'] is not None:
                assert_by_value(timestamp[0].text, transcript[i]['timestamp'], f'Message {i}', 'Timestamp')
            assert_by_value(text[0].text, transcript[i]['message'], f'Message {i}', 'Text')
        