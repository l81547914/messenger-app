from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

Window.clearcolor = (1, 1, 1, 1)

class ChatListScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        title = Label(text='Чаты', size_hint=(1, 0.1), color=(0,0,0,1),
                      font_size='24sp', bold=True)
        layout.add_widget(title)

        scroll = ScrollView(size_hint=(1, 0.8))
        chat_box = BoxLayout(orientation='vertical', size_hint_y=None, spacing=5)
        chat_box.bind(minimum_height=chat_box.setter('height'))

        contacts = ['Анна', 'Борис', 'Виктор', 'Галина', 'Дмитрий', 'Елена']
        for name in contacts:
            btn = Button(text=name, size_hint_y=None, height=60,
                         background_color=(0.9, 0.9, 0.9, 1), color=(0,0,0,1))
            btn.bind(on_release=lambda b, n=name: self.open_chat(n))
            chat_box.add_widget(btn)

        scroll.add_widget(chat_box)
        layout.add_widget(scroll)

        add_btn = Button(text='+ Добавить контакт', size_hint=(1, 0.1),
                         background_color=(0.2, 0.6, 1, 1))
        layout.add_widget(add_btn)
        self.add_widget(layout)

    def open_chat(self, name):
        chat_screen = self.manager.get_screen('chat')
        chat_screen.contact_name = name
        chat_screen.update_title()
        self.manager.current = 'chat'

class ChatScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.contact_name = ''
        layout = BoxLayout(orientation='vertical')

        header = BoxLayout(size_hint=(1, 0.1), padding=5)
        back_btn = Button(text='<', size_hint=(0.15, 1),
                          background_color=(0.2, 0.6, 1, 1))
        back_btn.bind(on_release=lambda x: setattr(self.manager, 'current', 'list'))
        self.title_label = Label(text='', color=(0,0,0,1), font_size='18sp')
        header.add_widget(back_btn)
        header.add_widget(self.title_label)
        layout.add_widget(header)

        self.messages_box = BoxLayout(orientation='vertical', size_hint_y=None,
                                       spacing=5, padding=5)
        self.messages_box.bind(minimum_height=self.messages_box.setter('height'))

        scroll = ScrollView(size_hint=(1, 0.75))
        scroll.add_widget(self.messages_box)
        layout.add_widget(scroll)

        input_row = BoxLayout(size_hint=(1, 0.15), padding=5, spacing=5)
        self.msg_input = TextInput(hint_text='Сообщение...', multiline=False,
                                    background_color=(0.95,0.95,0.95,1),
                                    foreground_color=(0,0,0,1))
        send_btn = Button(text='➤', size_hint=(0.2, 1),
                          background_color=(0.2, 0.6, 1, 1))
        send_btn.bind(on_release=self.send_message)
        input_row.add_widget(self.msg_input)
        input_row.add_widget(send_btn)
        layout.add_widget(input_row)

        self.add_widget(layout)

    def update_title(self):
        self.title_label.text = self.contact_name

    def send_message(self, instance):
        text = self.msg_input.text.strip()
        if not text:
            return
        bubble = Label(text=text, size_hint_y=None, height=45,
                       color=(0,0,0,1), halign='right', valign='middle')
        bubble.bind(size=lambda l, s: setattr(l, 'text_size', (s[0], None)))
        self.messages_box.add_widget(bubble)
        self.msg_input.text = ''
        self.messages_box.parent.scroll_y = 0

class MessengerApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(ChatListScreen(name='list'))
        sm.add_widget(ChatScreen(name='chat'))
        return sm

if __name__ == '__main__':
    MessengerApp().run()
