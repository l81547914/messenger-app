from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.popup import Popup

# Цвета Telegram
BG = (0.05, 0.08, 0.12, 1)          # #0e1621
HEADER = (0.09, 0.13, 0.17, 1)      # #17212b
MY_MSG = (0.17, 0.32, 0.47, 1)      # #2b5278
THEIR_MSG = (0.09, 0.13, 0.17, 1)   # #182533
TEXT = (1, 1, 1, 1)
GOLD = (1, 0.84, 0, 1)

Window.clearcolor = BG

# --- Экран входа по номеру ---
class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=dp(30), spacing=dp(20))
        
        title = Label(text='Your Phone Number', color=TEXT, font_size='24sp', bold=True, size_hint_y=None, height=dp(60))
        subtitle = Label(text='Please confirm your country code\nand enter your phone number.', color=(0.5, 0.5, 0.5, 1), font_size='14sp', size_hint_y=None, height=dp(60))
        
        self.phone_input = TextInput(
            hint_text='+7 999 123-45-67', multiline=False,
            background_color=HEADER, foreground_color=TEXT,
            font_size='20sp', padding=[dp(15), dp(15)], size_hint_y=None, height=dp(60)
        )
        
        next_btn = Button(
            text='NEXT', background_color=MY_MSG, color=TEXT,
            size_hint_y=None, height=dp(50), bold=True
        )
        next_btn.bind(on_release=self.go_to_main)
        
        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(self.phone_input)
        layout.add_widget(next_btn)
        self.add_widget(layout)

    def go_to_main(self, instance):
        self.manager.current = 'main'

# --- Главный экран (Чаты / Магазин) ---
class MainScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.stars = 1000000000 # 1 МИЛЛИАРД ЗВЕЗД
        
        main_layout = BoxLayout(orientation='vertical')
        
        # Шапка
        header = BoxLayout(size_hint=(1, 0.1), padding=dp(15))
        with header.canvas.before:
            Color(*HEADER)
            self.h_rect = RoundedRectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda x,y: setattr(self.h_rect,'pos',x.pos), size=lambda x,y: setattr(self.h_rect,'size',x.size))
        
        title = Label(text='Type telegram', color=TEXT, font_size='20sp', bold=True, halign='left')
        title.bind(size=lambda l,s: setattr(l, 'text_size', s))
        self.stars_lbl = Label(text=f'⭐ {self.stars}', color=GOLD, font_size='16sp', halign='right', bold=True)
        header.add_widget(title)
        header.add_widget(self.stars_lbl)
        main_layout.add_widget(header)

        # Контент
        self.content = BoxLayout()
        
        # Вкладка Чаты
        self.chat_tab = ScrollView()
        chat_list = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(2))
        chat_list.bind(minimum_height=chat_list.setter('height'))
        
        contacts = [('Анна', 'Привет! Как дела?'), ('Борис', 'Скинь код пожалуйста'), ('Виктор', 'Встречаемся в 18:00'), ('Галина', 'Спасибо за подарок!')]
        for name, msg in contacts:
            btn = Button(text=f'{name}\n[color=808080]{msg}[/color]', markup=True, size_hint_y=None, height=dp(70), background_color=BG, color=TEXT, font_size='16sp', halign='left')
            btn.bind(size=lambda l,s: setattr(l, 'text_size', (s[0], s[1])))
            btn.bind(on_release=lambda b, n=name: self.open_chat(n))
            chat_list.add_widget(btn)
            
        self.chat_tab.add_widget(chat_list)
        self.content.add_widget(self.chat_tab)
        
        # Вкладка Магазин
        self.shop_tab = BoxLayout(orientation='vertical', padding=dp(15), spacing=dp(10), opacity=0, disabled=True)
        shop_title = Label(text='Gifts', color=TEXT, size_hint_y=None, height=dp(40), bold=True, font_size='20sp')
        self.shop_tab.add_widget(shop_title)
        
        gifts = [('🐸 Пепе', 100), ('🧸 Мишка', 1000), ('🚀 Ракета', 100000), ('👑 Корона', 1000000)]
        for g_name, g_price in gifts:
            btn = Button(text=f'{g_name} - {g_price} ⭐', size_hint_y=None, height=dp(60), background_color=HEADER, color=TEXT, font_size='16sp')
            btn.bind(on_release=lambda b, n=g_name, p=g_price: self.buy_gift(n, p))
            self.shop_tab.add_widget(btn)
            
        self.content.add_widget(self.shop_tab)
        main_layout.add_widget(self.content)

        # Нижнее меню
        nav = BoxLayout(size_hint=(1, 0.1))
        chats_btn = Button(text='💬 Чаты', background_color=HEADER, background_normal='', color=MY_MSG)
        shop_btn = Button(text='🎁 Подарки', background_color=HEADER, background_normal='', color=(0.5, 0.5, 0.5, 1))
        chats_btn.bind(on_release=lambda x: self.switch_tab('chats', chats_btn, shop_btn))
        shop_btn.bind(on_release=lambda x: self.switch_tab('shop', shop_btn, chats_btn))
        nav.add_widget(chats_btn)
        nav.add_widget(shop_btn)
        main_layout.add_widget(nav)

        self.add_widget(main_layout)

    def switch_tab(self, tab, btn1, btn2):
        btn1.color = MY_MSG
        btn2.color = (0.5, 0.5, 0.5, 1)
        if tab == 'chats':
            self.chat_tab.opacity, self.chat_tab.disabled = 1, False
            self.shop_tab.opacity, self.shop_tab.disabled = 0, True
        else:
            self.chat_tab.opacity, self.chat_tab.disabled = 0, True
            self.shop_tab.opacity, self.shop_tab.disabled = 1, False

    def buy_gift(self, name, price):
        if self.stars >= price:
            self.stars -= price
            self.stars_lbl.text = f'⭐ {self.stars}'
            popup = Popup(title='Успех', content=Label(text=f'Вы подарили {name}!\nОсталось: {self.stars} ⭐', color=TEXT), size_hint=(0.8, 0.4), background_color=HEADER)
            popup.open()
        else:
            popup = Popup(title='Ошибка', content=Label(text='Недостаточно звёзд!', color=TEXT), size_hint=(0.8, 0.4), background_color=HEADER)
            popup.open()

    def open_chat(self, name):
        chat_screen = self.manager.get_screen('chat')
        chat_screen.contact_name = name
        chat_screen.update_title()
        self.manager.current = 'chat'

# --- Экран чата ---
class ChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.contact_name = ''
        layout = BoxLayout(orientation='vertical')

        header = BoxLayout(size_hint=(1, 0.12), padding=dp(10), spacing=dp(10))
        with header.canvas.before:
            Color(*HEADER)
            self.rect = RoundedRectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda x,y: setattr(self.rect,'pos',x.pos), size=lambda x,y: setattr(self.rect,'size',x.size))
        
        back_btn = Button(text='←', size_hint=(None, 1), width=dp(40), background_color=HEADER, background_normal='', color=MY_MSG, font_size='24sp')
        back_btn.bind(on_release=lambda x: setattr(self.manager, 'current', 'main'))
        self.title_label = Label(text='', color=TEXT, font_size='18sp', bold=True, halign='left')
        self.title_label.bind(size=lambda l,s: setattr(l, 'text_size', s))
        
        header.add_widget(back_btn)
        header.add_widget(self.title_label)
        layout.add_widget(header)

        self.messages_box = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(10), padding=dp(10))
        self.messages_box.bind(minimum_height=self.messages_box.setter('height'))
        scroll = ScrollView(size_hint=(1, 0.76))
        scroll.add_widget(self.messages_box)
        layout.add_widget(scroll)

        input_row = BoxLayout(size_hint=(1, 0.12), padding=dp(10), spacing=dp(10))
        self.msg_input = TextInput(hint_text='Message...', multiline=False, background_color=THEIR_MSG, foreground_color=TEXT)
        send_btn = Button(text='➤', size_hint=(None, 1), width=dp(50), background_color=MY_MSG, background_normal='')
        send_btn.bind(on_release=self.send_message)
        
        input_row.add_widget(self.msg_input)
        input_row.add_widget(send_btn)
        layout.add_widget(input_row)
        self.add_widget(layout)

    def update_title(self):
        self.title_label.text = self.contact_name

    def send_message(self, instance):
        text = self.msg_input.text.strip()
        if text:
            bubble = BoxLayout(size_hint_y=None, height=dp(45), padding=(dp(10), dp(5), dp(10), dp(5)), pos_hint={'right': 1})
            with bubble.canvas.before:
                Color(*MY_MSG)
                rect = RoundedRectangle(radius=[dp(15)])
            bubble.bind(pos=lambda x,y: setattr(rect,'pos',x.pos), size=lambda x,y: setattr(rect,'size',x.size))
            
            lbl = Label(text=text, color=TEXT, size_hint=(None, None), size=(dp(220), dp(35)), halign='left', valign='middle', text_size=(dp(220), None), padding=(dp(10), dp(10)))
            lbl.bind(texture_size=lbl.setter('size'))
            bubble.add_widget(lbl)
            
            self.messages_box.add_widget(bubble)
            self.msg_input.text = ''
            self.messages_box.parent.scroll_y = 0

class MessengerApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(ChatScreen(name='chat'))
        return sm

if __name__ == '__main__':
    MessengerApp().run()
