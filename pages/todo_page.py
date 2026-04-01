from playwright.sync_api import Page


class TodoPage:
    URL = "https://demo.playwright.dev/todomvc/#/"

    def __init__(self, page: Page):
        self.page = page
        self.new_todo_input = page.get_by_placeholder("What needs to be done?")
        self.todo_items = page.locator("ul.todo-list li")

    def navigate(self) -> None:
        self.page.goto(self.URL)

    def add_todo(self, text: str) -> None:
        self.new_todo_input.fill(text)
        self.new_todo_input.press("Enter")

    def get_todo_texts(self) -> list[str]:
        return self.todo_items.locator("label").all_text_contents()

    def toggle_todo(self, text: str) -> None:
        todo = self.todo_items.filter(has_text=text)
        todo.locator("input.toggle").click()

    def delete_todo(self, text: str) -> None:
        todo = self.todo_items.filter(has_text=text)
        todo.hover()
        todo.locator("button.destroy").click()

    def filter_by(self, name: str) -> None:
        self.page.get_by_role("link", name=name).click()

    def get_remaining_count(self) -> int:
        text = self.page.locator("span.todo-count").text_content() or ""
        # Text format: "X items left" or "1 item left"
        return int(text.split()[0])

    def edit_todo(self, old_text: str, new_text: str) -> None:
        todo = self.todo_items.filter(has_text=old_text)
        todo.locator("label").dblclick()
        edit_input = todo.locator("input.edit")
        edit_input.fill(new_text)
        edit_input.press("Enter")

    def clear_completed(self) -> None:
        self.page.get_by_role("button", name="Clear completed").click()

    def toggle_all(self) -> None:
        self.page.locator("label[for='toggle-all']").click()
