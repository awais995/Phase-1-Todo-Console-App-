"""
Main console application for the todo app.
Implements the menu loop and user interaction as specified.
"""

# Import using relative path from the project root
import sys
import os
# Add project root to Python path to allow imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from services.todo_service import TodoService


class TodoApp:
    """
    Main console application with menu loop.
    Implements the CLI contracts defined in the specification.
    """

    def __init__(self):
        """
        Initialize the TodoApp with a TodoService.
        """
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        """
        Display the formatted menu with numbered options and clear prompts.
        """
        print("\nConsole Todo Application")
        print("========================")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Complete Todo")
        print("4. Delete Todo")
        print("5. Exit")
        print()

    def get_user_choice(self) -> int:
        """
        Get and validate user menu selection.

        Returns:
            Integer representing the user's menu choice (1-5)

        Note: All user inputs must be validated before calling service methods
        """
        while True:
            try:
                choice = int(input("Enter your choice (1-5): "))
                if 1 <= choice <= 5:
                    return choice
                else:
                    print("Invalid menu selection. Please enter a number between 1 and 5.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 5.")

    def handle_add_todo(self):
        """
        Handle adding a new todo item based on user input.
        """
        title = input("Enter todo title: ").strip()
        if not title:
            print("Title cannot be empty. Todo not added.")
            return

        description = input("Enter description (optional): ").strip()

        try:
            todo_id = self.service.add_todo(title, description)
            print(f"Todo added with ID: {todo_id}")
        except ValueError as e:
            print(f"Error adding todo: {e}")

    def handle_view_todos(self):
        """
        Handle displaying all todo items to the user.
        """
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos exist.")
            return

        print("\nYour Todo List:")
        for todo in todos:
            status = "Complete" if todo.completed else "Pending"
            description = todo.description if todo.description else "(none)"
            print(f"ID: {todo.id} | Title: {todo.title} | Description: {description} | Status: {status}")

    def handle_complete_todo(self):
        """
        Handle marking a todo item as complete based on user input.
        """
        try:
            todo_id = int(input("Enter ID of todo to complete: "))
            success = self.service.complete_todo(todo_id)

            if success:
                print(f"Todo with ID {todo_id} marked as complete")
            else:
                print(f"Todo with ID {todo_id} does not exist. Please enter a valid ID.")
        except ValueError:
            print("Invalid input. Please enter a valid todo ID (number).")

    def handle_delete_todo(self):
        """
        Handle deleting a todo item based on user input.
        """
        try:
            todo_id = int(input("Enter ID of todo to delete: "))
            success = self.service.delete_todo(todo_id)

            if success:
                print(f"Todo with ID {todo_id} deleted")
            else:
                print(f"Todo with ID {todo_id} does not exist. Please enter a valid ID.")
        except ValueError:
            print("Invalid input. Please enter a valid todo ID (number).")

    def run(self):
        """
        Run the main application loop.
        """
        print("Welcome to the Console Todo Application!")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.handle_add_todo()
            elif choice == 2:
                self.handle_view_todos()
            elif choice == 3:
                self.handle_complete_todo()
            elif choice == 4:
                self.handle_delete_todo()
            elif choice == 5:
                self.running = False
                print("Goodbye!")

        print("Thank you for using the Console Todo Application!")


def main():
    """
    Main entry point for the application.
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()