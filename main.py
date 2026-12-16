from kivy.app import App
from kivy.uix.scrollview import ScrollView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class MicroCostApp(App):
    def build(self):
        self.title = "Microeconomie : Couts & Profit"
        scroll = ScrollView()
        layout = BoxLayout(orientation='vertical', padding=18, spacing=10, size_hint_y=None)
        layout.bind(minimum_height=layout.setter('height'))

        layout.add_widget(Label(
            text="Analyse des Couts (Microeconomie)",
            font_size='20sp',
            bold=True,
            size_hint_y=None,
            height=50
        ))

        self.cf_in = TextInput(hint_text="Cout Fixe (CF)", input_filter='float', multiline=False, size_hint_y=None, height=45)
        self.cv_in = TextInput(hint_text="Cout Variable (CV)", input_filter='float', multiline=False, size_hint_y=None, height=45)
        self.q_in = TextInput(hint_text="Quantite produite (Q)", input_filter='float', multiline=False, size_hint_y=None, height=45)
        self.p_in = TextInput(hint_text="Prix de vente unitaire (P) - Optionnel", input_filter='float', multiline=False, size_hint_y=None, height=45)
        self.ct0_in = TextInput(hint_text="CT precedente (CT0) - Pour Cm", input_filter='float', multiline=False, size_hint_y=None, height=45)
        self.q0_in = TextInput(hint_text="Quantite precedente (Q0) - Pour Cm", input_filter='float', multiline=False, size_hint_y=None, height=45)

        for widget in [self.cf_in, self.cv_in, self.q_in, self.p_in, self.ct0_in, self.q0_in]:
            layout.add_widget(widget)

        btn_calc = Button(text="Calculer & Analyser", background_color=(0.1, 0.55, 0.3, 1), font_size='18sp', size_hint_y=None, height=55)
        btn_calc.bind(on_press=self.calculate)
        layout.add_widget(btn_calc)

        btn_clear = Button(text="Effacer tout", background_color=(0.7, 0.2, 0.2, 1), font_size='16sp', size_hint_y=None, height=45)
        btn_clear.bind(on_press=self.clear_fields)
        layout.add_widget(btn_clear)

        self.res_label = Label(
            text="Entrez CF, CV et Q pour obtenir l'analyse complete.",
            font_size='15sp',
            size_hint_y=None,
            height=260,
            halign='left',
            valign='top'
        )
        self.res_label.bind(size=self.res_label.setter('text_size'))
        layout.add_widget(self.res_label)

        scroll.add_widget(layout)
        return scroll

    def calculate(self, instance):
        try:
            cf = float(self.cf_in.text)
            cv = float(self.cv_in.text)
            q = float(self.q_in.text)

            if q <= 0:
                self.res_label.text = "Erreur : La quantite (Q) doit etre superieure a 0."
                return

            ct = cf + cv
            cm = ct / q
            cfm = cf / q
            cvm = cv / q

            output = (
                f"--- RESULTATS DES COUTS ---\n"
                f"Cout Total (CT) : {ct:.2f}\n"
                f"Cout Moyen (CM) : {cm:.2f}\n"
                f"Cout Fixe Moyen (CFM) : {cfm:.2f}\n"
                f"Cout Variable Moyen (CVM) : {cvm:.2f}\n"
            )

            # Calcul du Cout Marginal (Cm) si Q0 et CT0 sont remplis
            if self.ct0_in.text and self.q0_in.text:
                ct0 = float(self.ct0_in.text)
                q0 = float(self.q0_in.text)
                if q != q0:
                    cmarg = (ct - ct0) / (q - q0)
                    output += f"Cout Marginal (Cm) : {cmarg:.2f}\n"
                else:
                    output += "Cout Marginal (Cm) : Indefini (Q = Q0)\n"

            # Calcul de la Recette Totale et du Profit si le Prix (P) est rempli
            if self.p_in.text:
                p = float(self.p_in.text)
                rt = p * q
                profit = rt - ct
                output += f"\n--- ANALYSE ECONOMIQUE ---\n"
                output += f"Recette Totale (RT) : {rt:.2f}\n"
                output += f"Profit Total (Pi) : {profit:.2f}\n"
                if profit > 0:
                    output += "Decision : Situation de Profit (P > CM)"
                elif profit < 0:
                    output += "Decision : Situation de Perte (P < CM)"
                else:
                    output += "Decision : Seuil de rentabilite (Profit nul)"

            self.res_label.text = output

        except ValueError:
            self.res_label.text = "Veuillez remplir au moins CF, CV et Q avec des chiffres valides."

    def clear_fields(self, instance):
        for field in [self.cf_in, self.cv_in, self.q_in, self.p_in, self.ct0_in, self.q0_in]:
            field.text = ""
        self.res_label.text = "Champs effaces. Pret pour un nouveau calcul."

if __name__ == '__main__':
    MicroCostApp().run(
