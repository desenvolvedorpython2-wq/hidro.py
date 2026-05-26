from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.properties import StringProperty, NumericProperty, ColorProperty
from kivy.uix.widget import Widget
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.graphics import Color, Ellipse, Line, Rectangle
import math
import random

# --- LOGOTIPO: ANEL BENZÊNICO ---
class BenzeneLogo(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.clear()
        cx, cy = self.center
        s = min(self.width, self.height) / 300 
        r = 75 * s
        
        points = []
        for i in range(6):
            angle = math.radians(i * 60)
            px = cx + r * math.cos(angle)
            py = cy + r * math.sin(angle)
            points.extend([px, py])

        with self.canvas:
            Color(0.02, 0.71, 0.83, 1)
            Line(points=points, width=2.5*s, joint='round', close=True)
            Color(0.02, 0.71, 0.83, 0.3) 
            Line(circle=(cx, cy, r * 0.6), width=1.5*s)
            Color(1, 1, 1, 1)
            Line(circle=(cx, cy, 20*s, 45, 315), width=3*s)

# --- DESENHO: BANDEIRA DE CHEGADA ---
class FinishFlag(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.clear()
        cx, cy = self.center
        s = min(self.width, self.height) / 300
        size = 120 * s
        grid_size = size / 4
        start_x = cx - size/2
        start_y = cy - size/2
        with self.canvas:
            Color(0.7, 0.7, 0.7, 1)
            Rectangle(pos=(start_x - 10*s, start_y - 20*s), size=(10*s, size + 40*s))
            for row in range(4):
                for col in range(4):
                    if (row + col) % 2 == 0:
                        Color(1, 1, 1, 1)
                    else:
                        Color(0, 0, 0, 1)
                    Rectangle(pos=(start_x + col * grid_size, start_y + row * grid_size), size=(grid_size, grid_size))

# --- INTERFACE KV ---
KV = '''
ScreenManager:
    HomeScreen:
    QuizScreen:
    ResultScreen:

<HomeScreen>:
    name: 'home'
    canvas.before:
        Color:
            rgba: 0.06, 0.09, 0.16, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        orientation: 'vertical'
        padding: dp(30)
        spacing: dp(20)

        AnchorLayout:
            size_hint_y: 0.5
            id: logo_container

        Label:
            text: "HIDRO QUIZ"
            font_size: dp(35)
            bold: True
            color: 0.02, 0.71, 0.83, 1
            size_hint_y: 0.1

        Label:
            text: "Química Orgânica & Hidrocarbonetos"
            font_size: dp(16)
            color: 0.7, 0.7, 0.7, 1
            size_hint_y: 0.1

        Button:
            text: "COMEÇAR QUIZ"
            size_hint: (0.8, None)
            pos_hint: {'center_x': 0.5}
            height: dp(65)
            background_color: 0.02, 0.71, 0.83, 1
            background_normal: ''
            on_release: root.manager.current = 'quiz'

<QuizScreen>:
    name: 'quiz'
    canvas.before:
        Color:
            rgba: 0.06, 0.09, 0.16, 1
        Rectangle:
            pos: self.pos
            size: self.size

    BoxLayout:
        orientation: 'vertical'
        padding: dp(15)
        spacing: dp(10)

        BoxLayout:
            size_hint_y: None
            height: dp(50)
            Button:
                text: "X"
                size_hint_x: None
                width: dp(50)
                background_color: 0.9, 0.2, 0.2, 1
                on_release: root.confirm_exit()
            Label:
                text: f"Questão {root.indice + 1} | Acertos: {root.pontos}"
                bold: True

        BoxLayout:
            size_hint_y: 0.35
            canvas.before:
                Color:
                    rgba: 0.12, 0.16, 0.23, 1
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [dp(15)]
            ScrollView:
                Label:
                    text: root.pergunta_atual
                    size_hint_y: None
                    height: self.texture_size[1] + dp(20)
                    text_size: self.width - dp(30), None
                    halign: 'center'
                    valign: 'middle'
                    font_size: dp(18)
                    padding: [dp(10), dp(10)]

        ScrollView:
            size_hint_y: 0.45
            GridLayout:
                id: options_grid
                cols: 1
                spacing: dp(10)
                size_hint_y: None
                height: self.minimum_height

        BoxLayout:
            orientation: 'vertical'
            size_hint_y: 0.2
            Label:
                text: root.feedback_text
                color: root.feedback_color
                text_size: self.width, None
                halign: 'center'
                italic: True
                font_size: dp(14)
            Button:
                id: btn_next
                text: "PRÓXIMA"
                size_hint_y: None
                height: dp(50)
                opacity: 0
                disabled: True
                on_release: root.proxima_pergunta()

<ResultScreen>:
    name: 'result'
    canvas.before:
        Color:
            rgba: 0.06, 0.09, 0.16, 1
        Rectangle:
            pos: self.pos
            size: self.size
    BoxLayout:
        orientation: 'vertical'
        padding: dp(40)
        spacing: dp(20)
        
        AnchorLayout:
            size_hint_y: 0.4
            id: result_icon_container

        Label:
            text: f"Fim de Jogo!\\nAcertos: {root.score_final}"
            font_size: dp(26)
            halign: 'center'
            size_hint_y: 0.3
            
        Button:
            text: "REINICIAR"
            size_hint_y: None
            height: dp(60)
            on_release: app.restart_quiz()
'''

class HomeScreen(Screen):
    def on_kv_post(self, base_widget):
        self.ids.logo_container.clear_widgets()
        self.ids.logo_container.add_widget(BenzeneLogo())

class ResultScreen(Screen):
    score_final = NumericProperty(0)
    def on_kv_post(self, base_widget):
        self.ids.result_icon_container.clear_widgets()
        self.ids.result_icon_container.add_widget(FinishFlag())

class QuizScreen(Screen):
    indice = NumericProperty(0)
    pontos = NumericProperty(0)
    pergunta_atual = StringProperty("Carregando...")
    feedback_text = StringProperty("")
    feedback_color = ColorProperty([1, 1, 1, 0])
    
    def __init__(self, **kw):
        super().__init__(**kw)
        self.banco = [
           {"p":"O gás natural veicular (GNV) é um combustível fóssil menos poluente, composto majoritariamente pelo hidrocarboneto de menor massa molar. Qual sua fórmula e geometria?", "o":["CH4, tetraédrica","C2H6, linear","CH4, planar","C2H2, angular"], "c":"CH4, tetraédrica", "exp":"O metano (CH4) é o menor alcano e possui geometria tetraédrica devido à hibridização sp3."},
  
  {"p":"Em refinarias de petróleo, a separação dos alcanos ocorre pela diferença no ponto de ebulição. Qual fator aumenta essa temperatura em cadeias lineares?", "o":["Aumento da massa molar","Diminuição da cadeia","Presença de ligações pi","Aumento de ramificações"], "c":"Aumento da massa molar", "exp":"Quanto maior a cadeia carbônica, maiores são as forças de London, elevando o ponto de ebulição."},
  
  {"p":"O eteno (etileno) é um hormônio gasoso que atua no amadurecimento de frutas. Estruturalmente, ele se diferencia dos alcanos por possuir:", "o":["Uma ligação tripla","Apenas ligações sigma","Uma ligação pi (π)","Cadeia fechada"], "c":"Uma ligação pi (π)", "exp":"O eteno é um alceno (C2H4) e possui uma ligação dupla, composta por uma ligação sigma e uma pi."},
  
  {"p":"O acetileno, utilizado em maçaricos de solda devido à sua alta temperatura de chama, pertence a qual classe de hidrocarbonetos?", "o":["Alcanos","Alcenos","Alcinos","Aromáticos"], "c":"Alcinos", "exp":"O acetileno (etino) possui uma tripla ligação, característica dos alcinos."},
  
  {"p":"Para nomear o hidrocarboneto ramificado 2,2,4-trimetilpentano, a regra da IUPAC prioriza:", "o":["A menor numeração dos radicais","A maior quantidade de carbonos na ramificação","A ordem alfabética inversa","A presença de heteroátomos"], "c":"A menor numeração dos radicais", "exp":"A numeração da cadeia principal deve começar pela extremidade que confere os menores números aos substituintes."},
  
  {"p":"Ao observar a queima de uma vela, percebe-se a liberação de fuligem (carbono sólido). Isso indica que ocorreu uma:", "o":["Combustão completa","Combustão incompleta","Oxidação catalítica","Polimerização"], "c":"Combustão incompleta", "exp":"A formação de carbono (fuligem) ou monóxido de carbono (CO) ocorre quando há falta de oxigênio."},
  
  {"p":"O benzeno é o precursor da maioria dos compostos aromáticos. Sua estabilidade singular deve-se ao fenômeno da:", "o":["Isomeria de cadeia","Ressonância das ligações pi","Hibridização sp","Solubilidade em água"], "c":"Ressonância das ligações pi", "exp":"A deslocalização dos elétrons pi no anel benzênico confere uma estabilidade extra à molécula."},
  
  {"p":"Hidrocarbonetos são as principais matérias-primas para a produção de plásticos. O polietileno é formado a partir da reação de:", "o":["Substituição no metano","Adição no eteno","Eliminação no propano","Condensação do benzeno"], "c":"Adição no eteno", "exp":"A polimerização do eteno ocorre pela quebra da ligação dupla em uma reação de adição sucessiva."},
  
  {"p":"Um motorista percebe um odor forte de 'ovo podre' e mau funcionamento do motor. Isso pode indicar a presença de enxofre na gasolina, que é uma mistura de:", "o":["Ácidos e bases","Apenas polímeros","Hidrocarbonetos e impurezas","Sais minerais"], "c":"Hidrocarbonetos e impurezas", "exp":"A gasolina é uma mistura complexa de hidrocarbonetos (C5 a C12) e pode conter contaminantes como o enxofre."},
  
  {"p":"A fórmula geral CnH2n-2 representa qual categoria de hidrocarbonetos de cadeia aberta?", "o":["Alcanos","Alcenos","Alcinos","Cicloalcanos"], "c":"Alcinos", "exp":"Os alcinos possuem uma tripla ligação, o que reduz em 4 o número de hidrogênios em relação aos alcanos."},
  
  {"p":"Qual o prefixo IUPAC utilizado para identificar uma cadeia principal que contém 9 átomos de carbono?", "o":["Oct-","Non-","Dec-","Hept-"], "c":"Non-", "exp":"O prefixo para 9 carbonos é 'non-', seguindo a lógica met, et, prop, but, pent, hex, hept, oct, non, dec."},
  
  {"p":"O GLP (Gás Liquefeito de Petróleo), usado em cozinhas, é composto basicamente por:", "o":["Metano e eteno","Propano e butano","Octano e decano","Benzeno e tolueno"], "c":"Propano e butano", "exp":"O gás de cozinha é uma mistura de hidrocarbonetos leves (C3 e C4) que se liquefazem sob pressão."},
  
  {"p":"Hidrocarbonetos cíclicos saturados, como o cicloexano, possuem a mesma fórmula geral de qual outra classe?", "o":["Alcanos","Alcenos","Alcinos","Aromáticos"], "c":"Alcenos", "exp":"Tanto cicloalcanos quanto alcenos possuem a fórmula geral CnH2n (isômeros de função)."},
  
  {"p":"Em um motor a combustão, o monóxido de carbono (CO) é perigoso por ser um gás:", "o":["Explosivo e visível","Tóxico e inodoro","Comburente e azulado","Nobre e inerte"], "c":"Tóxico e inodoro", "exp":"O CO liga-se à hemoglobina de forma estável, impedindo o transporte de oxigênio no sangue."},
  
  {"p":"A tetravalência do carbono, postulada por Kekulé, afirma que este átomo deve realizar:", "o":["2 ligações iônicas","3 ligações dativas","4 ligações covalentes","6 ligações metálicas"], "c":"4 ligações covalentes", "exp":"O carbono pertence ao grupo 14 e precisa de 4 elétrons para completar o octeto através de compartilhamento."},

  {"p":"Diferente dos alcanos, os alcenos reagem facilmente com bromo (Br2). Essa reação é do tipo:", "o":["Substituição","Eliminação","Adição","Neutralização"], "c":"Adição", "exp":"A ligação pi dos alcenos é rompida para a entrada dos átomos de bromo na molécula."},

  {"p":"O hex-1-eno e o cicloexano possuem a mesma fórmula molecular (C6H12). Esse caso exemplifica:", "o":["Alotropia","Isomeria","Ressonância","Radioatividade"], "c":"Isomeria", "exp":"Compostos com mesma fórmula molecular e estruturas diferentes são chamados de isômeros."},

  {"p":"O que caracteriza um hidrocarboneto de cadeia ramificada?", "o":["Presença de pelo menos um carbono terciário ou quaternário","Presença de ligações duplas","Formação de um ciclo fechado","Presença de átomos de oxigênio"], "c":"Presença de pelo menos um carbono terciário ou quaternário", "exp":"Ramificações ocorrem quando carbonos estão ligados a mais de dois outros carbonos fora da linha principal."},

  {"p":"Qual a fórmula molecular do alcano linear que possui 6 átomos de carbono?", "o":["C6H6","C6H12","C6H14","C6H10"], "c":"C6H14", "exp":"Seguindo a fórmula CnH2n+2: (6 * 2) + 2 = 14."},

  {"p":"O n-octano e o 2,2,4-trimetilpentano são isômeros. Qual deles possui menor ponto de ebulição?", "o":["n-octano","2,2,4-trimetilpentano","Ambos são iguais","O de maior massa molar"], "c":"2,2,4-trimetilpentano", "exp":"Quanto mais ramificada a cadeia, menor a superfície de contato e menores as forças de atração, baixando o ponto de ebulição."},

  {"p":"A principal fonte natural de hidrocarbonetos aromáticos e alifáticos na economia mundial é o:", "o":["Carvão vegetal","Biodiesel","Petróleo","Xisto betuminoso"], "c":"Petróleo", "exp":"O petróleo é uma mistura complexa formada pela decomposição de matéria orgânica ao longo de milhões de anos."},

  {"p":"O propeno é um monômero usado na fabricação de recipientes plásticos. Sua fórmula molecular é:", "o":["C3H8","C3H6","C3H4","C4H8"], "c":"C3H6", "exp":"Alcenos seguem a fórmula CnH2n. Para 3 carbonos, temos 6 hidrogênios."},

  {"p":"Qual o nome do radical orgânico derivado do metano pela perda de um hidrogênio?", "o":["Etil","Metil","Propil","Butil"], "c":"Metil", "exp":"O radical -CH3 é chamado de metil."},

  {"p":"Hidrocarbonetos são apolares e, portanto, são solúveis em:", "o":["Água","Álcool comum","Gasolina (outros hidrocarbonetos)","Soluções ácidas"], "c":"Gasolina (outros hidrocarbonetos)", "exp":"A regra 'semelhante dissolve semelhante' indica que substâncias apolares dissolvem-se em outras apolares."},

  {"p":"A combustão completa de qualquer hidrocarboneto produzirá obrigatoriamente:", "o":["CO e H2O","CO2 e H2O","C e H2","O2 e CO2"], "c":"CO2 e H2O", "exp":"Na presença de oxigênio suficiente, o carbono oxida a CO2 e o hidrogênio a H2O."},

  {"p":"O prefixo 'But-' na nomenclatura orgânica indica uma cadeia com:", "o":["2 carbonos","3 carbonos","4 carbonos","5 carbonos"], "c":"4 carbonos", "exp":"Met(1), Et(2), Prop(3), But(4)."},

  {"p":"Alcanos realizam preferencialmente reações de substituição porque:", "o":["São muito reativos","São saturados e estáveis","Possuem ligações duplas","São solúveis em água"], "c":"São saturados e estáveis", "exp":"Por não terem ligações pi para romper (adição), os alcanos precisam trocar um hidrogênio por outro átomo."},

  {"p":"O 'querosene' é uma fração do petróleo usada em aviação. Ele é composto por hidrocarbonetos com cadeia:", "o":["Mais curta que a gasolina","Mais longa que a gasolina","Igual ao metano","Aromática simples"], "c":"Mais longa que a gasolina", "exp":"O querosene possui cadeias de C12 a C15, enquanto a gasolina fica entre C5 e C12."},

  {"p":"A hibridização do carbono que realiza apenas ligações simples em um alcano é do tipo:", "o":["sp","sp2","sp3","dsp2"], "c":"sp3", "exp":"O carbono saturado possui quatro orbitais híbridos sp3 orientados para os vértices de um tetraedro."},

  {"p":"O antraceno e o naftaleno (naftalina) são exemplos de hidrocarbonetos:", "o":["Alifáticos","Acíclicos","Aromáticos polinucleares","Alcinos"], "c":"Aromáticos polinucleares", "exp":"Possuem dois ou mais anéis benzênicos fundidos em sua estrutura."},

  {"p":"Qual a fórmula molecular do propan-1-ol se ele fosse convertido no hidrocarboneto saturado correspondente?", "o":["C3H6","C3H8","C3H4","C2H6"], "c":"C3H8", "exp":"O hidrocarboneto saturado com 3 carbonos é o propano (C3H8)."},

  {"p":"Uma cadeia carbônica que apresenta apenas carbonos e hidrogênios, sem ciclos e sem duplas ligações é:", "o":["Um alceno","Um alcino","Um alcano acíclico","Um hidrocarboneto aromático"], "c":"Um alcano acíclico", "exp":"Alcanos acíclicos são hidrocarbonetos de cadeia aberta e saturada."},

  {"p":"A diferença fundamental entre um hidrocarboneto saturado e um insaturado é:", "o":["O número de carbonos","A presença de ligações duplas ou triplas","A solubilidade em água","A cor da substância"], "c":"A presença de ligações duplas ou triplas", "exp":"Saturados possuem apenas ligações simples; insaturados possuem ligações múltiplas (duplas/triplas)."},

  {"p":"O gás metano é um dos principais vilões do efeito estufa. Além dos aterros sanitários, ele é produzido na:", "o":["Fotossíntese","Digestão de ruminantes (gado)","Respiração humana","Formação de nuvens"], "c":"Digestão de ruminantes (gado)", "exp":"A fermentação entérica no sistema digestivo do gado libera grandes quantidades de CH4."},

  {"p":"Na nomenclatura de alcenos, a numeração da cadeia principal deve começar da extremidade mais próxima da:", "o":["Ramificação","Ligação dupla","Extremidade direita","Carga positiva"], "c":"Ligação dupla", "exp":"A insaturação (dupla ou tripla) tem prioridade sobre as ramificações na numeração da cadeia."},

  {"p":"O que é um 'heteroátomo' em uma cadeia orgânica (embora não presente em hidrocarbonetos puros)?", "o":["Um carbono diferente","Um átomo diferente de C e H entre carbonos","Um hidrogênio ionizado","Um isótopo de carbono"], "c":"Um átomo diferente de C e H entre carbonos", "exp":"Oxigênio, nitrogênio e enxofre são exemplos comuns de heteroátomos em outras funções orgânicas."},

  {"p":"O cicloexano é um solvente industrial. Se ele perder dois hidrogênios e formar uma dupla ligação, ele se torna:", "o":["Benzeno","Cicloexeno","Hexino","Hexano"], "c":"Cicloexeno", "exp":"A introdução de uma dupla ligação em um ciclo transforma o alcano em alceno (cicloexeno)."},

  {"p":"Em termos de densidade, a maioria dos hidrocarbonetos líquidos, quando comparados à água, são:", "o":["Mais densos","Menos densos","De mesma densidade","Solúveis"], "c":"Menos densos", "exp":"A gasolina e o óleo flutuam na água porque os hidrocarbonetos são menos densos."},

  {"p":"O termo 'parafina', usado para velas, é um sinônimo histórico para qual classe de hidrocarbonetos?", "o":["Alcanos","Alcenos","Alcinos","Aromáticos"], "c":"Alcanos", "exp":"O termo vem de 'parum affinis' (pouca afinidade), devido à baixa reatividade dos alcanos."},

  {"p":"Qual o nome do hidrocarboneto aromático mais simples, de fórmula C6H6?", "o":["Tolueno","Xileno","Benzeno","Naftaleno"], "c":"Benzeno", "exp":"O benzeno é a unidade básica da química dos compostos aromáticos."},

  {"p":"A queima do diesel libera óxidos de nitrogênio e fuligem. O diesel é uma fração do petróleo com cadeias de aproximadamente:", "o":["1 a 4 carbonos","5 a 10 carbonos","12 a 20 carbonos","Acima de 50 carbonos"], "c":"12 a 20 carbonos", "exp":"O diesel situa-se entre o querosene e os óleos lubrificantes em termos de tamanho de cadeia."},

  {"p":"Quantos hidrogênios possui o alcino de menor cadeia, o etino?", "o":["2","4","6","8"], "c":"2", "exp":"O etino (C2H2) possui dois carbonos unidos por uma tripla ligação, restando um H para cada."},

  {"p":"Um hidrocarboneto que possui uma cadeia fechada e ligações duplas alternadas é classificado como:", "o":["Alicíclico","Aromático","Alifático","Saturado"], "c":"Aromático", "exp":"Anéis com ligações duplas conjugadas (como o benzeno) são aromáticos."},

  {"p":"Qual a fórmula molecular do pent-2-eno?", "o":["C5H12","C5H10","C5H8","C6H12"], "c":"C5H10", "exp":"Pent indica 5 carbonos; -eno indica uma dupla ligação (CnH2n)."},

  {"p":"A regra de Markownikoff é aplicada em reações de adição em alcenos para prever:", "o":["A cor do produto","A posição onde o hidrogênio se ligará","A velocidade da reação","A quebra da cadeia"], "c":"A posição onde o hidrogênio se ligará", "exp":"O hidrogênio liga-se preferencialmente ao carbono da dupla que tiver mais hidrogênios."},

  {"p":"O metano também é conhecido como 'gás dos pântanos'. Ele é formado pela:", "o":["Oxidação do ferro","Decomposição anaeróbica da matéria orgânica","Evaporação da água salgada","Queima de plásticos"], "c":"Decomposição anaeróbica da matéria orgânica", "exp":"Bactérias metanogênicas produzem CH4 em ambientes sem oxigênio."},

  {"p":"Na destilação do petróleo, qual fração sai no topo da torre (menor temperatura)?", "o":["Asfalto","Óleo diesel","Gases de petróleo","Gasolina"], "c":"Gases de petróleo", "exp":"Os gases (C1-C4) possuem os menores pontos de ebulição e saem primeiro."},

  {"p":"O radical isopropil possui quantos átomos de carbono?", "o":["2","3","4","5"], "c":"3", "exp":"Propil indica 3 carbonos; 'iso' indica que a ligação ocorre no carbono central."},

  {"p":"O que define uma cadeia carbônica homogênea?", "o":["Possui apenas ligações simples","Não possui átomos diferentes de carbono entre os carbonos da cadeia","É totalmente linear","Possui apenas hidrogênios"], "c":"Não possui átomos diferentes de carbono entre os carbonos da cadeia", "exp":"Cadeias homogêneas não possuem heteroátomos dividindo a sequência de carbonos."},

  {"p":"O polipropileno é um plástico resistente ao calor. Ele é um polímero obtido do:", "o":["Eteno","Propeno","Buteno","Metano"], "c":"Propeno", "exp":"O propeno (ou propileno) é o monômero que gera o polipropileno por adição."}
        ]

    def on_enter(self):
        random.shuffle(self.banco)
        self.reset_quiz()

    def reset_quiz(self):
        self.indice = 0
        self.pontos = 0
        self.carregar_pergunta()

    def carregar_pergunta(self):
        if self.indice >= len(self.banco):
            self.finalizar_quiz()
            return

        p = self.banco[self.indice]
        self.pergunta_atual = p["p"]
        self.feedback_text = ""
        self.feedback_color = [1, 1, 1, 0]
        self.ids.btn_next.opacity = 0
        self.ids.btn_next.disabled = True
        
        opcoes = list(p["o"])
        random.shuffle(opcoes)

        self.ids.options_grid.clear_widgets()
        for opt in opcoes:
            btn = Button(
                text=opt, 
                size_hint_y=None, 
                height=dp(55), 
                background_normal='',
                halign='center',
                valign='middle'
            )
            btn.bind(size=lambda instance, value: setattr(instance, 'text_size', (instance.width, None)))
            btn.background_color = (0.12, 0.16, 0.23, 1)
            btn.bind(on_release=self.verificar_resposta)
            self.ids.options_grid.add_widget(btn)

    def verificar_resposta(self, instance):
        correta = self.banco[self.indice]["c"]
        explicacao = self.banco[self.indice]["exp"]
        
        for btn in self.ids.options_grid.children:
            btn.disabled = True
            if btn.text == correta:
                btn.background_color = (0.1, 0.7, 0.3, 1) 
            elif btn == instance:
                btn.background_color = (0.9, 0.2, 0.2, 1) 
        
        if instance.text == correta:
            self.pontos += 1
            self.feedback_text = f"Correto! {explicacao}"
            self.feedback_color = (0.4, 1, 0.6, 1)
        else:
            self.feedback_text = f"Incorreto. {explicacao}"
            self.feedback_color = (1, 0.4, 0.4, 1)
            
        self.ids.btn_next.opacity = 1
        self.ids.btn_next.disabled = False

    def confirm_exit(self):
        self.manager.current = 'home'

    def proxima_pergunta(self):
        self.indice += 1
        self.carregar_pergunta()

    def finalizar_quiz(self):
        self.manager.get_screen('result').score_final = self.pontos
        self.manager.current = 'result'

class HidroQuizApp(App):
    def build(self):
        return Builder.load_string(KV)

    def restart_quiz(self):
        self.root.current = 'home'

if __name__ == '__main__':
    HidroQuizApp().run()