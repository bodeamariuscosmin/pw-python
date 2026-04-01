import pytest

from pages.todo_page import TodoPage


@pytest.mark.regression
class TestAddTodoParameterized:
    @pytest.mark.parametrize(
        "todo_text",
        [
            "Simple task",
            "Task with special chars !@#$%^&*()",
            "12345",
            "TODO: meta todo",
        ],
    )
    def test_add_various_todos(self, todo_page: TodoPage, todo_text: str) -> None:
        todo_page.add_todo(todo_text)
        todos = todo_page.get_todo_texts()
        assert todo_text in todos


@pytest.mark.smoke
class TestTodoCount:
    def test_item_count_updates_on_add(self, todo_page: TodoPage) -> None:
        todo_page.add_todo("First")
        todo_page.add_todo("Second")
        assert todo_page.get_remaining_count() == 2

    @pytest.mark.critical
    def test_item_count_updates_on_complete(self, todo_page: TodoPage) -> None:
        task_to_complete = "Task one"
        todo_page.add_todo(task_to_complete)
        todo_page.add_todo("Task two")
        todo_page.toggle_todo(task_to_complete)
        assert todo_page.get_remaining_count() == 1


@pytest.mark.regression
class TestEditTodo:
    def test_edit_todo_text(self, todo_page: TodoPage) -> None:
        original_text = "Original text"
        updated_text = "Updated text"
        todo_page.add_todo(original_text)
        todo_page.edit_todo(original_text, updated_text)
        assert updated_text in todo_page.get_todo_texts()
        assert original_text not in todo_page.get_todo_texts()


@pytest.mark.regression
class TestClearCompleted:
    def test_clear_completed_removes_done_todos(self, todo_page: TodoPage) -> None:
        task_to_keep = "Keep me"
        task_to_complete = "Complete me"
        todo_page.add_todo(task_to_keep)
        todo_page.add_todo(task_to_complete)
        todo_page.toggle_todo(task_to_complete)
        todo_page.clear_completed()
        todos = todo_page.get_todo_texts()
        assert task_to_complete not in todos
        assert task_to_keep in todos


@pytest.mark.regression
class TestToggleAll:
    def test_toggle_all_completes_everything(self, todo_page: TodoPage) -> None:
        todo_page.add_todo("Task 1")
        todo_page.add_todo("Task 2")
        todo_page.toggle_all()
        todo_page.filter_by("Completed")
        assert len(todo_page.get_todo_texts()) == 2

    def test_toggle_all_uncompletes_everything(self, todo_page: TodoPage) -> None:
        todo_page.add_todo("Task 1")
        todo_page.add_todo("Task 2")
        todo_page.toggle_all()
        todo_page.toggle_all()
        todo_page.filter_by("Active")
        assert len(todo_page.get_todo_texts()) == 2
