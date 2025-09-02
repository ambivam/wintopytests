"""
Debug script to analyze TodoApp controls and test different methods
"""

from todo_automation import TodoAppAutomator
import time

def main():
    automator = TodoAppAutomator()
    
    try:
        if not automator.launch_app():
            print("Failed to launch TodoApp")
            return
        
        time.sleep(2)
        
        # First, add some items to test with
        print("=== ADDING TEST ITEMS ===")
        test_items = ["Test Item 1", "Test Item 2", "Test Item 3"]
        for item in test_items:
            success = automator.add_todo_item(item)
            print(f"Added '{item}': {success}")
            time.sleep(0.5)
        
        time.sleep(2)  # Wait for items to appear
        
        # Print full window structure
        print("\n=== FULL WINDOW STRUCTURE ===")
        automator.main_window.print_control_identifiers()
        
        # Get the CheckedListBox control
        print("\n=== DEBUGGING CHECKEDLISTBOX ===")
        todo_list = automator.main_window.child_window(auto_id="clbTasks", control_type="System.Windows.Forms.CheckedListBox")
        
        # Check if control exists and is visible
        print(f"Control exists: {todo_list.exists()}")
        print(f"Control is_visible: {todo_list.is_visible()}")
        print(f"Control is_enabled: {todo_list.is_enabled()}")
        
        # Try different text extraction methods
        print("\n=== TEXT EXTRACTION METHODS ===")
        
        try:
            texts = todo_list.texts()
            print(f"texts(): {texts}")
        except Exception as e:
            print(f"texts() failed: {e}")
        
        try:
            count = todo_list.item_count()
            print(f"item_count(): {count}")
            
            for i in range(count):
                try:
                    item = todo_list.item(i)
                    text = item.window_text()
                    print(f"item({i}).window_text(): '{text}'")
                except Exception as e:
                    print(f"item({i}) failed: {e}")
        except Exception as e:
            print(f"item_count() failed: {e}")
        
        # Try to get children
        try:
            children = todo_list.children()
            print(f"\nchildren() count: {len(children)}")
            for i, child in enumerate(children):
                try:
                    text = child.window_text()
                    class_name = child.class_name()
                    print(f"child[{i}] ({class_name}): '{text}'")
                except Exception as e:
                    print(f"child[{i}]: {e}")
        except Exception as e:
            print(f"children() failed: {e}")
        
        # Try alternative approaches
        print("\n=== ALTERNATIVE APPROACHES ===")
        
        # Try finding ListBox instead
        try:
            listbox = automator.main_window.child_window(class_name="ListBox")
            if listbox.exists():
                print("Found ListBox control")
                print(f"ListBox texts(): {listbox.texts()}")
                print(f"ListBox item_count(): {listbox.item_count()}")
        except Exception as e:
            print(f"ListBox approach failed: {e}")
        
        # Try finding any control with todo text
        try:
            all_children = automator.main_window.descendants()
            print(f"\nTotal descendants: {len(all_children)}")
            
            for i, child in enumerate(all_children):
                try:
                    text = child.window_text()
                    if text and any(test_word in text.lower() for test_word in ['test', 'item']):
                        class_name = child.class_name()
                        print(f"Found todo text in {class_name}: '{text}'")
                except:
                    continue
                    
        except Exception as e:
            print(f"Descendants search failed: {e}")
        
        input("\nPress Enter to close...")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
