from datetime import date
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class AgeCalculatorApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=30, spacing=15)
        
        self.title_label = Label(text="Age Calculator", font_size=32, size_hint=(1, 0.2))
        self.layout.add_widget(self.title_label)
        
        self.year_input = TextInput(hint_text="Birth Year (e.g. 1998)", input_filter='int', multiline=False, font_size=22)
        self.month_input = TextInput(hint_text="Birth Month (1-12)", input_filter='int', multiline=False, font_size=22)
        self.day_input = TextInput(hint_text="Birth Day (1-31)", input_filter='int', multiline=False, font_size=22)
        
        self.layout.add_widget(self.year_input)
        self.layout.add_widget(self.month_input)
        self.layout.add_widget(self.day_input)
        
        self.calc_btn = Button(text="Calculate Age", font_size=24, background_color=(0.18, 0.64, 0.31, 1))
        self.calc_btn.bind(on_press=self.calculate_age)
        self.layout.add_widget(self.calc_btn)
        
        self.result_label = Label(text="Result will appear here", font_size=22, size_hint=(1, 0.3))
        self.layout.add_widget(self.result_label)
        
        return self.layout

    def calculate_age(self, instance):
        try:
            year = int(self.year_input.text)
            month = int(self.month_input.text)
            day = int(self.day_input.text)
            
            birth_date = date(year, month, day)
            today = date.today()
            
            if birth_date > today:
                self.result_label.text = "Error: Date is in the future!"
                return

            years = today.year - birth_date.year
            months = today.month - birth_date.month
            days = today.day - birth_date.day

            if days < 0:
                months -= 1
                prev_month = today.month - 1 or 12
                prev_year = today.year if today.month != 1 else today.year - 1
                days_in_prev_month = (date(prev_year, prev_month % 12 + 1, 1) - date(prev_year, prev_month, 1)).days
                days += days_in_prev_month

            if months < 0:
                years -= 1
                months += 12

            self.result_label.text = f"Age: {years} Years, {months} Months, {days} Days"
        except ValueError:
            self.result_label.text = "Error: Please enter a valid date!"

if __name__ == '__main__':
    AgeCalculatorApp().run()

