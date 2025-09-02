"""
Comprehensive TodoApp automation example demonstrating all functions
"""

from todo_automation import TodoAppAutomator
import time

def main():
    # Initialize the automator
    automator = TodoAppAutomator()
    
    try:
        # Launch and connect to TodoApp
        print("Launching TodoApp...")
        if not automator.launch_app():
            print("Failed to launch TodoApp")
            return
        
        # Wait for app to be ready
        time.sleep(2)
        
        # Step 1: Add new todo items
        print("\n=== STEP 1: Adding new todo items ===")
        new_todos = [
            "Write project proposal",
            "Review code changes",
            "Update unit tests",
            "Deploy to production"
        ]
        
        for todo in new_todos:
            success = automator.add_todo_item(todo)
            if success:
                print(f"✓ Added: {todo}")
            else:
                print(f"✗ Failed to add: {todo}")
            time.sleep(1)
        
        # Step 2: Get current todo list with status
        print("\n=== STEP 2: Getting current todo list ===")
        todos = automator.get_todo_list()
        
        if todos:
            print(f"Found {len(todos)} todo items:")
            for i, todo in enumerate(todos):
                status = "✓ COMPLETED" if todo['checked'] else "○ PENDING"
                print(f"{i}: [{status}] {todo['text']}")
        else:
            print("No todo items found.")
            return
        
        # Step 3: Mark some items as complete (by index)
        print("\n=== STEP 3: Marking items as complete ===")
        items_to_complete = [0, 2]  # Mark first and third items
        
        for index in items_to_complete:
            if index < len(todos):
                success = automator.mark_todo_complete(index)
                if success:
                    print(f"✓ Marked item {index} as complete: {todos[index]['text']}")
                else:
                    print(f"✗ Failed to mark item {index} as complete")
                time.sleep(0.5)
        
        # Step 4: Show updated list
        print("\n=== STEP 4: Updated todo list ===")
        updated_todos = automator.get_todo_list()
        completed_count = 0
        
        for i, todo in enumerate(updated_todos):
            status = "✓ COMPLETED" if todo['checked'] else "○ PENDING"
            if todo['checked']:
                completed_count += 1
            print(f"{i}: [{status}] {todo['text']}")
        
        print(f"\nSummary: {completed_count} completed, {len(updated_todos) - completed_count} pending")
        
        # Step 5: Delete selected (checked) items
        if completed_count > 0:
            print(f"\n=== STEP 5: Deleting {completed_count} completed items ===")
            response = input(f"Delete {completed_count} completed items? (y/n): ")
            
            if response.lower() == 'y':
                success = automator.delete_selected_todos()
                if success:
                    print("✓ Successfully deleted completed items")
                    
                    # Show final list
                    final_todos = automator.get_todo_list()
                    print(f"\nFinal todo list ({len(final_todos)} items remaining):")
                    for i, todo in enumerate(final_todos):
                        status = "✓" if todo['checked'] else "○"
                        print(f"{i}: [{status}] {todo['text']}")
                else:
                    print("✗ Failed to delete completed items")
            else:
                print("Deletion cancelled.")
        else:
            print("\n=== STEP 5: No completed items to delete ===")
        
        print("\n=== AUTOMATION COMPLETE ===")
        input("Press Enter to close the application...")
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
    except Exception as e:
        print(f"Error: {str(e)}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
