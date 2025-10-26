import flet as ft

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    tovar_history = []
    history_tovar= ft.Text("список товаров: ")


    def add_tovar(_):
        tovar = tovar_input.value

        if tovar:
            tovar_history.append(f"{tovar}")
            history_tovar.value = "список товаров:\n" + "\n".join(tovar_history)
            tovar_input.value = ""

        page.update()

    def delete_tovar(_):
        tovar_history.clear()
        history_tovar.value = "список товаров:"
        page.update()
        

    tovar_input = ft.TextField(label="Ведите товар!", expand=True)

    add_tovar_button = ft.ElevatedButton("Добавить", on_click=add_tovar)
    delete_tovar_button = ft.ElevatedButton("Очистить список", on_click=delete_tovar)


    
    page.add(ft.Row([tovar_input, add_tovar_button], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
             delete_tovar_button, history_tovar)



ft.app(target=main)