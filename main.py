from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
import random
from kivy.clock import Clock

AZUL = (0, 0.4, 1, 1)
VERMELHO = (1, 0, 0, 1)
PRETO = (0.1, 0.1, 0.1, 1)

class Jogo(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.x, self.y = 5, 8
        self.ex, self.ey = 5, 1
        self.vida = 200
        self.vida_inimigo = 200
        self.pontos = 0
        self.bala_x = -1; self.bala_y = -1
        self.titulo = Label(
            text='BLINDADO\nFeito por João Paulo\nVida: 200 | Inimigo: 200',
            size_hint=(1, 0.18), font_size=22)
        self.add_widget(self.titulo)
        self.campo = GridLayout(cols=10, rows=10, size_hint=(1, 0.58))
        self.casas = []
        for i in range(100):
            casa = Button(text='', background_color=PRETO, background_normal='')
            self.casas.append(casa)
            self.campo.add_widget(casa)
        self.add_widget(self.campo)
        linha1 = BoxLayout(size_hint=(1, 0.12))
        linha2 = BoxLayout(size_hint=(1, 0.12))
        botoes = [
            (linha1, 'ESQUERDA', lambda b: self.mover(-1, 0)),
            (linha1, 'CIMA', lambda b: self.mover(0, -1)),
            (linha1, 'DIREITA', lambda b: self.mover(1, 0)),
            (linha2, 'BAIXO', lambda b: self.mover(0, 1)),
            (linha2, 'FOGO', self.disparar),
        ]
        for linha, texto, acao in botoes:
            btn = Button(text=texto, font_size=20)
            btn.bind(on_press=acao)
            linha.add_widget(btn)
        self.add_widget(linha1)
        self.add_widget(linha2)
        self.desenhar()

    def mostrar_vida(self, mensagem=''):
        self.titulo.text = (f'BLINDADO - Pontos: {self.pontos}\n'
                            f'Feito por João Paulo\n'
                            f'Vida: {self.vida} | Inimigo: {self.vida_inimigo}{mensagem}')

    def desenhar(self):
        for linha in range(10):
            for coluna in range(10):
                casa = self.casas[linha * 10 + coluna]
                if coluna == self.x and linha == self.y:
                    casa.background_color = AZUL
                    casa.text = '[JP]>'
                elif coluna == self.ex and linha == self.ey:
                    casa.background_color = VERMELHO
                    casa.text = 'X'
                elif coluna == self.bala_x and linha == self.bala_y:
                    casa.text = '>>>'; casa.color = AMARELO lse    casa.background_color = PRETO
               else:
                    casa.text = ''; casa.background_color = PRETO
    def mover(self, dx, dy):
        self.x = max(0, min(9, self.x + dx))
        self.y = max(0, min(9, self.y + dy))
        if random.random() < 0.3:
            self.vida -= 10
            if self.vida <= 0:
                self.vida = 200
                self.mostrar_vida('\nPERDESTE! Vida outra vez a 200')
            else:
                self.mostrar_vida('\nO inimigo acertou-te! -10')
        self.desenhar()

    def disparar(self, b):
        try:
            from jnius import autoclass
            autoclass('android.media.ToneGenerator')(3,100).startTone(93,200)
        except:
            pass
          self.bala_x = self.x + 1
          self.bala_y = self.y
          Clock.schedule_interval(self.mover_bala, 0.2)
          self.desenhar()
          if self.x == self.ex or self.y == self.ey:
             self.vida_inimigo -= 10
            if self.vida_inimigo <= 0:
                self.pontos += 1
                self.vida_inimigo = 200
                self.ex = random.randint(0, 9)
                self.ey = random.randint(0, 5)
                self.mostrar_vida('\nINIMIGO DESTRUÍDO!')
            else:
                self.mostrar_vida('\nAcertaste! -10')
        else:
            self.mostrar_vida('\nFalhaste! Alinha-te com o vermelho')
        self.desenhar()
def mover_bala(self, dt):
        self.bala_x += 1
        if self.bala_x > 9:
            self.bala_x = -1
            self.bala_y = -1
            Clock.unschedule(self.mover_bala)
        self.desenhar()
class BlindadoApp(App):
    def build(self):
        return Jogo()

BlindadoApp().run()
