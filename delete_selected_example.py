"""
Example script to delete selected (checked) todo items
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
        
        # Display current todos
        for i, todo in enumerate(todos):
            status = "✓" if todo['checked'] else "○"
            print(f"{i}: [{status}] {todo['text']}")
        
        # Count checked items
        checked_items = [todo for todo in todos if todo['checked']]
        
        if not checked_items:
            print("\nNo items are currently checked for deletion.")
            print("Marking first two items as complete for demonstration...")
            
            # Mark first two items as complete
            for i in range(min(2, len(todos))):
                automator.mark_todo_complete(i)
                time.sleep(0.5)
            
            # Refresh the list
            todos = automator.get_todo_list()
            checked_items = [todo for todo in todos if todo['checked']]
        
        print(f"\nFound {len(checked_items)} checked items to delete:")
        for todo in checked_items:
            print(f"  - {todo['text']}")
        
        # Confirm deletion
        response = input(f"\nDelete {len(checked_items)} selected items? (y/n): ")
        
        if response.lower() == 'y':
            print("Deleting selected items...")
            success = automator.delete_selected_todos()
            
            if success:
                print("✓ Successfully deleted selected items")
                
                # Show updated list
                print("\nUpdated todo list:")
                updated_todos = automator.get_todo_list()
                if updated_todos:
                    for i, todo in enumerate(updated_todos):
                        status = "✓" if todo['checked'] else "○"
                        print(f"{i}: [{status}] {todo['text']}")
                else:
                    print("No remaining todo items.")
            else:
                print("✗ Failed to delete selected items")
        else:
            print("Deletion cancelled.")
        
        input("\nPress Enter to close the application...")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
