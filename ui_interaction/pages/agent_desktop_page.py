from ui_interaction.components.top_bar import TopBar
from ui_interaction.components.chat_panel import ChatPanel
from ui_interaction.components.workspace import Workspace
from ui_interaction.ui_interaction import UIInteraction

class AgentDesktopPage:
    def __init__(self, ui: UIInteraction):
        self._ui = ui
        self.top_bar = TopBar(ui, '[data-testid="desktop-header"]', 'Top bar', 'MOCK AGENT WORKSPACE', 'Agent Desktop Console')
        self.chat_panel = ChatPanel(ui, '[data-testid="chat-transcript"]', 'Chat panel', 'LIVE CONVERSATION', 'Chat Interaction Window')
        self.workspace = Workspace(ui, 'section.workspace-side', 'Workspace')
    
    def validate(self, is_chat_accepted, agent_status, workspace_tab, interaction_information, transcript, customer_profile):
        self.top_bar.validate(agent_status, interaction_information['agentDesktopStatus'])
        self.chat_panel.validate(is_chat_accepted, agent_status, interaction_information['queueName'], transcript)
        self.workspace.validate(is_chat_accepted, workspace_tab, interaction_information, transcript, customer_profile)