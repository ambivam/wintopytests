"""
Example script to get current todo list with status from TodoApp
"""

from todo_automation import TodoAppAutomator
import time

def main():
    # Initialize the automator
    automator = TodoAppAutomator()
    
    try:
        # Launch and connect to TodoApp
        if not automator.launch_app():
            print("Failed to launch TodoApp")
            return
        
        # Wait for app to be ready
        time.sleep(2)
        
        # Get current todo list
        print("Retrieving current todo list...")
        todos = automator.get_todo_list()
        
        if todos:
            print(f"\nFound {len(todos)} todo items:")
            print("-" * 50)
            
            for i, todo in enumerate(todos):
                status = "✓ COMPLETED" if todo['checked'] else "○ PENDING"
                print(f"{i+1}. [{status}] {todo['text']}")
            
            # Count completed vs pending
            completed = sum(1 for todo in todos if todo['checked'])
            pending = len(todos) - completed
            
            print("-" * 50)
            print(f"Summary: {completed} completed, {pending} pending")
            
        else:
            print("No todo items found or unable to read the list.")
        
        input("\nPress Enter to close the application...")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
