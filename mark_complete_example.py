"""
Example script to mark todo items as complete by index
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
        
        # Get current todo list first
        print("Current todo list:")
        todos = automator.get_todo_list()
        
        if not todos:
            print("No todo items found.")
            return
        
        # Display current todos with indices
        for i, todo in enumerate(todos):
            status = "✓" if todo['checked'] else "○"
            print(f"{i}: [{status}] {todo['text']}")
        
        # Mark specific items as complete
        items_to_complete = [0, 2]  # Mark first and third items as complete
        
        print(f"\nMarking items {items_to_complete} as complete...")
        
        for index in items_to_complete:
            if index < len(todos):
                success = automator.mark_todo_complete(index)
                if success:
                    print(f"✓ Marked item {index} as complete: {todos[index]['text']}")
                else:
                    print(f"✗ Failed to mark item {index} as complete")
                time.sleep(0.5)
            else:
                print(f"✗ Index {index} is out of range")
        
        # Show updated list
        print("\nUpdated todo list:")
        updated_todos = automator.get_todo_list()
        for i, todo in enumerate(updated_todos):
            status = "✓" if todo['checked'] else "○"
            print(f"{i}: [{status}] {todo['text']}")
        
        input("\nPress Enter to close the application...")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
