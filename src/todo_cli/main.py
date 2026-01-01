"""
Main entry point for the Todo CLI application.
"""

from .service import TodoService
from .commands import CommandHandler


def main():
    """
    Implement the main application loop with continuous input prompt.
    Display initial usage instructions.
    Continuously prompt the user for input until the exit command is issued.
    Ensure each command produces immediate feedback.
    Ensure the application exits cleanly.
    """
    print("Welcome to the Todo CLI Application!")
    print("Type 'help' for available commands or 'quit' to exit.")
    print()

    # Initialize service and command handler
    service = TodoService()
    command_handler = CommandHandler(service)

    # Main application loop
    while True:
        try:
            # Get user input
            user_input = input("> ").strip()

            # Handle empty input
            if not user_input:
                continue

            # Process the command
            success, message = command_handler.handle_command(user_input)

            # Display the result
            print(message)

            # Check if it's time to exit
            if user_input.lower() in ["quit", "exit"]:
                break

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break
        except Exception as e:
            # Implement graceful error handling in main loop to prevent crashes
            print(f"An unexpected error occurred: {e}")
            print("Please try again or type 'quit' to exit.")


if __name__ == "__main__":
    main()
