"""
Example script to add new todo items to TodoApp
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
        
        # List of new todo items to add
        new_todos = [
            "Review project requirements",
            "Update documentation",
            "Test automation scripts",
            "Deploy to staging environment",
            "Schedule team meeting"
        ]
        
        print("Adding new todo items...")
        for todo in new_todos:
            success = automator.add_todo_item(todo)
            if success:
                print(f"✓ Added: {todo}")
            else:
                print(f"✗ Failed to add: {todo}")
            time.sleep(1)  # Small delay between additions
        
        print("\nAll todo items added successfully!")
        input("Press Enter to close the application...")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
