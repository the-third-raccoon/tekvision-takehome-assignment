from selenium.webdriver.common.by import By
from types import SimpleNamespace
from ui_interaction.components.abstract.base_panel import BasePanel
from ui_interaction.components.card import Card
from ui_interaction.components.button import Button
from ui_interaction.components.chat_stream import ChatStream
from utils.constants import AgentStatus
from utils.assertions import assert_by_value

class ChatPanel(BasePanel):
    def __init__(self, ui, selector, name, eyebrow, heading):
        header = f'{selector} div.panel-heading.chat-heading'
        body = f'{selector} div.chat-prestage'
        self.locators = SimpleNamespace()
        self.locators.SELF = (By.CSS_SELECTOR, selector)
        self.locators.EYEBROW = (By.CSS_SELECTOR, f'{selector} p.eyebrow')
        self.locators.HEADING = (By.CSS_SELECTOR, f'{selector} h2')
        self.locators.BADGE = (By.CSS_SELECTOR, f'{selector} span.panel-badge')
        super().__init__(ui, name, eyebrow, heading)

        self.waiting_card = Card(ui, f'{body} [data-testid="chat-waiting"]', 'Waiting card', 'AWAITING ELIGIBILITY', 'No active chat yet')
        self.invite_card = Card(ui, f'{body} [data-testid="chat-invite"]', 'Invite card', 'INCOMING CHAT', 'New chat invite')
        self.accept_chat_invite_button = Button(ui, f'{body} [data-testid="accept-chat-invite"]', 'Accept chat invite button', 'Accept Chat')
        self.chat_stream = ChatStream(ui, f'{selector} div.chat-stream', 'Chat stream')
    
    def get_badge(self):
        return self._ui.get_text(self.locators.BADGE)
    
    def validate(self, is_chat_accepted, agent_status, queue_name, transcript):
        if is_chat_accepted:
            assert True, 'True'
            assert_by_value(self.chat_stream.is_displayed(), True, 'Chat stream', 'Is present')
            self.chat_stream.validate(transcript)
        else:
            assert_by_value(self.chat_stream.is_displayed(), False, 'Chat stream', 'Is present')
            self._validate_chat_panel_card(agent_status, queue_name)
        self._validate_chat_panel_header(is_chat_accepted, agent_status, len(transcript))

    def _validate_chat_panel_header(self, is_chat_accepted, agent_status, transcript_length):
        super().validate()
        if is_chat_accepted:
            assert_by_value(self.get_badge(), f'{str(transcript_length)} messages', 'Chat panel', 'Badge')
        else:
            assert_by_value(self.get_badge(), f'Agent {agent_status}', 'Chat panel', 'Badge')

    def _validate_chat_panel_card(self, agent_status, queue_name):
        if agent_status == AgentStatus.READY.value:
            assert_by_value(self.invite_card.is_displayed(), True, 'Invite card', 'Is present')
            assert_by_value(self.accept_chat_invite_button.is_displayed(), True, 'Accept chat invite button', 'Is present')
            assert_by_value(self.waiting_card.is_displayed(), False, 'Waiting card', 'Is present')
            self.invite_card.validate(f'A conversation from {queue_name} is ready for acceptance.')
            self.accept_chat_invite_button.validate()
        else:
            assert_by_value(self.waiting_card.is_displayed(), True, 'Waiting card', 'Is present')
            assert_by_value(self.invite_card.is_displayed(), False, 'Invite card', 'Is present')
            assert_by_value(self.accept_chat_invite_button.is_displayed(), False, 'Accept chat invite button', 'Is present')
            self.waiting_card.validate(f'Agent status is {agent_status}. A chat invite will appear when the desktop decides the agent can receive work.')

    