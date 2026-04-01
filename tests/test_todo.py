import pytest

from pages.todo_page import TodoPage


@pytest.mark.smoke
class TestAddTodo:
    def test_add_todo_english(self, todo_page: TodoPage) -> None:
        text_to_input = "Buy groceries"
        todo_page.add_todo(text_to_input)

        assert text_to_input in todo_page.get_todo_texts()

    @pytest.mark.regression
    def test_add_todo_non_english(self, todo_page: TodoPage) -> None:
        text_to_input = "Купить молоко"
        todo_page.add_todo(text_to_input)

        assert text_to_input in todo_page.get_todo_texts()

    @pytest.mark.regression
    def test_add_todo_with_numbers(self, todo_page: TodoPage) -> None:
        text_to_input = "Buy 3 apples and 2 oranges"
        todo_page.add_todo(text_to_input)

        assert text_to_input in todo_page.get_todo_texts()


@pytest.mark.smoke
class TestTodoActions:
    @pytest.mark.critical
    def test_complete_todo_appears_in_completed_view(self, todo_page: TodoPage) -> None:
        text_to_input = "Task to complete"
        todo_page.add_todo(text_to_input)
        todo_page.toggle_todo(text_to_input)
        todo_page.filter_by("Completed")

        assert text_to_input in todo_page.get_todo_texts()

    @pytest.mark.critical
    def test_delete_todo_removed_from_all_views(self, todo_page: TodoPage) -> None:
        task_to_delete = "Task to delete"
        task_to_keep = "Task to keep"
        todo_page.add_todo(task_to_keep)
        todo_page.add_todo(task_to_delete)
        todo_page.toggle_todo(task_to_delete)
        todo_page.delete_todo(task_to_delete)

        for view in ["All", "Active", "Completed"]:
            todo_page.filter_by(view)
            assert task_to_delete not in todo_page.get_todo_texts()


@pytest.mark.regression
class TestFilters:
    def test_active_filter_shows_only_active(self, todo_page: TodoPage) -> None:
        active_task = "Active task"
        completed_task = "Completed task"
        todo_page.add_todo(active_task)
        todo_page.add_todo(completed_task)
        todo_page.toggle_todo(completed_task)
        todo_page.filter_by("Active")

        visible = todo_page.get_todo_texts()

        assert active_task in visible
        assert completed_task not in visible

    def test_completed_filter_shows_only_completed(self, todo_page: TodoPage) -> None:
        active_task = "Active task"
        completed_task = "Completed task"
        todo_page.add_todo(active_task)
        todo_page.add_todo(completed_task)
        todo_page.toggle_todo(completed_task)
        todo_page.filter_by("Completed")

        visible = todo_page.get_todo_texts()

        assert completed_task in visible
        assert active_task not in visible
