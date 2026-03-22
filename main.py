from dataclasses import dataclass


@dataclass
class TextOperation:
    operation_type: str  # "add" or "delete"
    character: str


class TextEditor:
    def __init__(self) -> None:
        self.text: list[str] = []
        self.operation_stack: list[TextOperation] = []

    def current_text(self) -> str:
        return "".join(self.text)

    def display(self) -> None:
        print(f"Current text: {self.current_text()}")

    def add_text(self, char: str) -> None:
        self.text.append(char)
        self.operation_stack.append(TextOperation("add", char))
        self.display()

    def delete_text(self) -> None:
        if not self.text:
            print("Nothing to delete.")
            self.display()
            return

        deleted_char = self.text.pop()
        self.operation_stack.append(TextOperation("delete", deleted_char))
        self.display()

    def undo(self) -> None:
        if not self.operation_stack:
            print("Nothing to undo.")
            self.display()
            return

        last_operation = self.operation_stack.pop()

        if last_operation.operation_type == "add":
            if self.text:
                self.text.pop()
        elif last_operation.operation_type == "delete":
            self.text.append(last_operation.character)

        self.display()


def print_help() -> None:
    print("Commands:")
    print("  add <char>   Add one character")
    print("  <char>       Shortcut to add one character")
    print("  delete       Delete the last character")
    print("  undo         Undo the last add/delete operation")
    print("  show         Display current text")
    print("  help         Show commands")
    print("  quit         Exit program")


def main() -> None:
    editor = TextEditor()

    print("Simple Text Editor with Undo")
    print_help()
    editor.display()

    while True:
        try:
            command = input("\nEnter command: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not command:
            continue

        if command == "quit":
            print("Goodbye!")
            break

        if command == "help":
            print_help()
            continue

        if command == "show":
            editor.display()
            continue

        if command == "delete":
            editor.delete_text()
            continue

        if command == "undo":
            editor.undo()
            continue

        if command.startswith("add "):
            value = command[4:]
            if len(value) != 1:
                print("Please provide exactly one character: add <char>")
                continue
            editor.add_text(value)
            continue

        if len(command) == 1:
            editor.add_text(command)
            continue

        print("Invalid command. Type 'help' to see available commands.")


if __name__ == "__main__":
    main()
