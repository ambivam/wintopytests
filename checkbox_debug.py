"""
Debug script specifically for checkbox interaction testing
"""

from todo_automation import TodoAppAutomator
import time

def test_checkbox_methods(automator):
    """Test different methods to activate checkboxes"""
    
    todo_list = automator.main_window.child_window(auto_id="clbTasks", control_type="System.Windows.Forms.CheckedListBox")
    
    if not todo_list.exists():
        print("CheckedListBox not found")
        return
    
    item_count = todo_list.item_count()
    if item_count == 0:
        print("No items in the list")
        return
    
    print(f"Testing checkbox methods on {item_count} items...")
    
    # Get rectangle info
    rect = todo_list.rectangle()
    print(f"List rectangle: left={rect.left}, top={rect.top}, width={rect.width()}, height={rect.height()}")
    
    item_height = rect.height() // item_count
    print(f"Calculated item height: {item_height}")
    
    # Test item 0
    test_item = 0
    click_y = rect.top + (test_item * item_height) + (item_height // 2)
    
    print(f"\nTesting different click positions for item {test_item}:")
    
    # Test different X positions
    test_positions = [
        (rect.left + 5, "Far left (checkbox area)"),
        (rect.left + 15, "Left side"),
        (rect.left + 25, "Near checkbox"),
        (rect.left + 40, "Text start area"),
        (rect.left + 60, "Text middle"),
        (rect.left + 100, "Text right")
    ]
    
    for click_x, description in test_positions:
        print(f"\nTrying {description} at ({click_x}, {click_y})")
        
        try:
            # Single click
            todo_list.click_input(coords=(click_x, click_y))
            time.sleep(0.5)
            print(f"  Single click: Done")
            
            # Check if anything changed (visual inspection needed)
            input(f"  Did the checkbox change? Press Enter to continue...")
            
        except Exception as e:
            print(f"  Single click failed: {e}")
    
    # Test keyboard methods
    print(f"\nTesting keyboard methods:")
    
    try:
        # Method 1: Select and space
        todo_list.select(test_item)
        time.sleep(0.3)
        print("Selected item, now pressing space...")
        todo_list.type_keys(" ")
        time.sleep(0.5)
        input("Did space key work? Press Enter...")
        
    except Exception as e:
        print(f"Space key method failed: {e}")
    
    try:
        # Method 2: Select and Enter
        todo_list.select(test_item)
        time.sleep(0.3)
        print("Selected item, now pressing Enter...")
        todo_list.type_keys("{ENTER}")
        time.sleep(0.5)
        input("Did Enter key work? Press Enter...")
        
    except Exception as e:
        print(f"Enter key method failed: {e}")

def main():
    automator = TodoAppAutomator()
    
    try:
        if not automator.launch_app():
            print("Failed to launch TodoApp")
            return
        
        time.sleep(2)
        
        # Add a test item if none exist
        print("Adding test item...")
        automator.add_todo_item("Test Checkbox Item")
        time.sleep(1)
        
        # Test checkbox methods
        test_checkbox_methods(automator)
        
        input("\nPress Enter to close...")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
