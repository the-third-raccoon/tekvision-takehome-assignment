from enum import Enum

class AgentStatus(Enum):
    READY = 'Ready'
    NOT_READY = 'Not Ready'
    OFFLINE = 'Offline'

class WorkspaceTab(Enum):
    INTERACTION_INFORMATION = 'Interaction Information'
    CUSTOMER_PROFILE = 'Customer Profile'