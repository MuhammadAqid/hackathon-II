"""Main entry point for the todo application CLI."""

import sys
from .parsers import create_parser
from .commands import (
    add_command, list_command, update_command,
    delete_command, complete_command, incomplete_command
)
from ..application.services import TodoService


def main():
    """Main function for the todo application."""
    parser = create_parser()
    args = parser.parse_args()

    # If no command was provided, show help
    if not args.command:
        parser.print_help()
        sys.exit(2)

    # Create the service instance
    service = TodoService()

    # Dispatch to the appropriate command handler
    try:
        if args.command == 'add':
            result = add_command(service, args)
        elif args.command == 'list':
            result = list_command(service, args)
        elif args.command == 'update':
            result = update_command(service, args)
        elif args.command == 'delete':
            result = delete_command(service, args)
        elif args.command == 'complete':
            result = complete_command(service, args)
        elif args.command == 'incomplete':
            result = incomplete_command(service, args)
        else:
            parser.print_help()
            result = 2

        sys.exit(result)

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()