import pyforms
from pyforms.gui.basewidget import BaseWidget
from pyforms.controls import ControlText
from pyforms.controls import ControlButton
from pyforms import start_app

class ExemploSimples(BaseWidget):
    def __init__(self):
        super(ExemploSimples, self).__init__("ExemploSimples")
        
        self._nome = ControlText("Nome", "Default value")
        self._sobrenome = ControlText("Sobrenome")
        self._nomeCompleto = ControlText("Nome completo")
        self._button = ControlButton("Pressione o botão")
        
if __name__ == "__main__":
    start_app(ExemploSimples)