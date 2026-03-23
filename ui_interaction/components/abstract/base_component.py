from ui_interaction.ui_interaction import UIInteraction
from abc import ABC, abstractmethod
from types import SimpleNamespace

class BaseComponent:
    def __init__(self, ui, name):
        self._ui = ui
        self.validators = SimpleNamespace()
        self.validators.name = name
        self._validate_required_attrs(self, 'locators')
        self._validate_required_attrs(self.locators, 'SELF')
    
    def _validate_required_attrs(self, obj, name):
        if not hasattr(obj, name):
            raise NotImplementedError(
                f"{self.__class__.__name__} must define '{name}'"
            )

    def is_displayed(self):
        return self._ui.is_displayed(self.locators.SELF)
    
    @abstractmethod
    def validate(self, *args, **kwargs):
        pass