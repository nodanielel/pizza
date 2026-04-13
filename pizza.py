import flet as ft

def main(page: ft.Page):

    def togglePepperini(e):
        pepperini.visible = pepperiniSwitch.value
        page.update()

    def toggleChicha(e):
        chicha.visible = chichaSwitch.value
        page.update()

    def toggleBacon(e):
        bacon.visible = baconSwitch.value
        page.update()

    page.title = "Pizza"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    pan = ft.Image(src="images/pan.png", width=300, height=300)

    pepperini = ft.Image(src="images/pepperini.png",width=300,height=300,visible=False)

    chicha = ft.Image(src="images/chicha.png",width=300,height=300,visible=False)

    bacon = ft.Image(src="images/bacon.png",width=300,height=300,visible=False)

    pizzaStack = ft.Stack(width=300,height=300,controls=[pan,pepperini,chicha,bacon])

    pepperiniSwitch = ft.Switch(label="Pepperini", on_change=togglePepperini)
    chichaSwitch = ft.Switch(label="Chicha", on_change=toggleChicha)
    baconSwitch = ft.Switch(label="Bacon", on_change=toggleBacon)

    switchesContainer = ft.Container(content=ft.Column([pepperiniSwitch,chichaSwitch,baconSwitch]))

    page.add(pizzaStack,switchesContainer)

ft.run(main=main, assets_dir="assets")
