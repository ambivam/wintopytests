#!/usr/bin/env python3
"""
Debug script to precisely analyze checkbox positions and test different interaction methods
"""

import time
import logging
from pywinauto import Application
from pywinauto.controls.win32_controls import ButtonWrapper
from pywinauto.controls.common_controls import ListViewWrapper

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def analyze_checkbox_control():
    """Analyze the exact structure and positioning of checkboxes"""
    try:
        # First launch the TodoApp
        app_path = r"C:\todo_pywin\publish\TodoApp.exe"
        print(f"Launching TodoApp from: {app_path}")
        
        app = Application().start(app_path)
        time.sleep(2)  # Wait for app to start
        
        # Connect to the TodoApp
        main_window = app.window(title="Todo List Application")
        
        # Activate window
        main_window.set_focus()
        main_window.restore()
        time.sleep(0.5)
        
        # Get the CheckedListBox
        todo_list = main_window.child_window(auto_id="clbTasks", control_type="System.Windows.Forms.CheckedListBox")
        
        print("=== CheckedListBox Analysis ===")
        print(f"Rectangle: {todo_list.rectangle()}")
        print(f"Item count: {todo_list.item_count()}")
        print(f"Texts: {todo_list.texts()}")
        
        # Get detailed rectangle info
        rect = todo_list.rectangle()
        print(f"Left: {rect.left}, Top: {rect.top}, Right: {rect.right}, Bottom: {rect.bottom}")
        print(f"Width: {rect.width()}, Height: {rect.height()}")
        
        # Calculate item positions
        item_count = todo_list.item_count()
        if item_count > 0:
            item_height = rect.height() // item_count
            print(f"Calculated item height: {item_height}")
            
            for i in range(min(item_count, 4)):  # Analyze first 4 items
                item_top = rect.top + (i * item_height)
                item_center_y = item_top + (item_height // 2)
                
                print(f"\nItem {i}:")
                print(f"  Top: {item_top}, Center Y: {item_center_y}")
                print(f"  Checkbox area X positions to try:")
                
                # Test different X positions
                for x_offset in [5, 10, 15, 20, 25, 30]:
                    checkbox_x = rect.left + x_offset
                    print(f"    X offset {x_offset}: ({checkbox_x}, {item_center_y})")
        
        # Try to get more detailed control info
        print("\n=== Control Methods Available ===")
        methods = [method for method in dir(todo_list) if not method.startswith('_')]
        checkbox_methods = [m for m in methods if 'check' in m.lower()]
        print(f"Checkbox-related methods: {checkbox_methods}")
        
        click_methods = [m for m in methods if 'click' in m.lower()]
        print(f"Click-related methods: {click_methods}")
        
        return todo_list, rect, item_count
        
    except Exception as e:
        logger.error(f"Error analyzing control: {str(e)}")
        return None, None, 0

def test_checkbox_interactions(todo_list, rect, item_count):
    """Test different methods to interact with checkboxes"""
    if not todo_list or item_count == 0:
        print("No valid control or items to test")
        return
    
    print("\n=== Testing Checkbox Interactions ===")
    
    # Test item 0 (first item)
    test_item = 0
    item_height = rect.height() // item_count
    item_center_y = rect.top + (test_item * item_height) + (item_height // 2)
    
    # Method 1: Try different click coordinates
    print(f"\nMethod 1: Testing different click coordinates for item {test_item}")
    for x_offset in [8, 12, 15, 18, 22, 25]:
        try:
            click_x = rect.left + x_offset
            print(f"Trying click at ({click_x}, {item_center_y})")
            
            todo_list.set_focus()
            time.sleep(0.2)
            todo_list.click_input(coords=(click_x, item_center_y))
            time.sleep(0.5)
            
            print(f"  Clicked at offset {x_offset}")
            
        except Exception as e:
            print(f"  Failed at offset {x_offset}: {str(e)}")
    
    # Method 2: Try right-click to see context menu
    print(f"\nMethod 2: Testing right-click for context menu")
    try:
        click_x = rect.left + 15
        todo_list.right_click_input(coords=(click_x, item_center_y))
        time.sleep(1)
        print("Right-clicked successfully")
    except Exception as e:
        print(f"Right-click failed: {str(e)}")
    
    # Method 3: Try selecting item first, then space
    print(f"\nMethod 3: Select item then space key")
    try:
        todo_list.set_focus()
        time.sleep(0.2)
        
        # Try to select the item
        todo_list.select(test_item)
        time.sleep(0.3)
        print("Item selected")
        
        # Send space key
        todo_list.type_keys(" ")
        time.sleep(0.5)
        print("Space key sent")
        
    except Exception as e:
        print(f"Select+Space failed: {str(e)}")
    
    # Method 4: Try double-click
    print(f"\nMethod 4: Double-click test")
    try:
        click_x = rect.left + 15
        todo_list.double_click_input(coords=(click_x, item_center_y))
        time.sleep(0.5)
        print("Double-clicked")
    except Exception as e:
        print(f"Double-click failed: {str(e)}")

def test_alternative_approaches():
    """Test alternative approaches using Windows API or different libraries"""
    print("\n=== Alternative Approaches ===")
    
    try:
        # Try using pywinauto's backend directly
        from pywinauto import backend
        print(f"Available backends: {backend.registry.backends}")
        
        # Try win32 backend specifically
        app_win32 = Application(backend="win32").connect(title="Todo List Application")
        main_window_win32 = app_win32.window(title="Todo List Application")
        
        print("Connected using win32 backend")
        
        # Try to find checkbox controls directly
        checkboxes = main_window_win32.descendants(control_type="CheckBox")
        print(f"Found {len(checkboxes)} checkbox controls")
        
        for i, checkbox in enumerate(checkboxes[:3]):  # Test first 3
            try:
                print(f"Checkbox {i}: {checkbox.rectangle()}")
                checkbox.click()
                time.sleep(0.3)
                print(f"  Clicked checkbox {i}")
            except Exception as e:
                print(f"  Failed to click checkbox {i}: {str(e)}")
                
    except Exception as e:
        print(f"Alternative approach failed: {str(e)}")

def main():
    """Main debug function"""
    print("Starting precise checkbox debug analysis...")
    
    # Step 1: Analyze the control structure
    todo_list, rect, item_count = analyze_checkbox_control()
    
    if todo_list:
        # Step 2: Test different interaction methods
        test_checkbox_interactions(todo_list, rect, item_count)
        
        # Step 3: Try alternative approaches
        test_alternative_approaches()
    
    print("\nDebug analysis complete. Check the output above for insights.")

if __name__ == "__main__":
    main()
