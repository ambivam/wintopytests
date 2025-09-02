"""
TodoApp Desktop Automation Script using pywinauto
This script launches and automates the TodoApp.exe application
"""

import time
import os
from pywinauto import Application
from pywinauto.findwindows import ElementNotFoundError
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TodoAppAutomator:
    def __init__(self, app_path=r"C:\todo_pywin\publish\TodoApp.exe"):
        self.app_path = app_path
        self.app = None
        self.main_window = None
        self.checked_items = set()  # Track which items we've marked as complete
        
    def launch_app(self):
        """Launch the TodoApp application"""
        try:
            if not os.path.exists(self.app_path):
                raise FileNotFoundError(f"Application not found at: {self.app_path}")
            
            logger.info(f"Launching TodoApp from: {self.app_path}")
            self.app = Application().start(self.app_path)
            
            # Wait for the application to load
            time.sleep(3)
            
            # Connect to the main window
            self.connect_to_window()
            
            logger.info("TodoApp launched successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to launch TodoApp: {str(e)}")
            return False
    
    def connect_to_window(self):
        """Connect to the TodoApp main window"""
        try:
            # Try different window identification methods based on the actual window title
            window_titles = ["Todo List Application", "TodoApp", "Todo", "MainWindow"]
            
            for title in window_titles:
                try:
                    if title == "Todo List Application":
                        # Exact match for the specific title we see in the screenshot
                        self.main_window = self.app.window(title=title)
                    else:
                        self.main_window = self.app.window(title_re=f".*{title}.*")
                    
                    self.main_window.wait('ready', timeout=5)
                    logger.info(f"Connected to window: {title}")
                    return True
                except (ElementNotFoundError, Exception):
                    continue
            
            # If specific titles don't work, try to get the top window
            self.main_window = self.app.top_window()
            self.main_window.wait('ready', timeout=5)
            logger.info("Connected to top window")
            return True
            
        except Exception as e:
            logger.error(f"Failed to connect to window: {str(e)}")
            return False
    
    def print_window_info(self):
        """Print information about the current window and its controls"""
        try:
            if not self.main_window:
                logger.error("No window connected")
                return
            
            logger.info("=== Window Information ===")
            logger.info(f"Window Title: {self.main_window.window_text()}")
            logger.info(f"Window Class: {self.main_window.class_name()}")
            
            # Print control identifiers
            logger.info("\n=== Available Controls ===")
            self.main_window.print_control_identifiers()
            
        except Exception as e:
            logger.error(f"Error getting window info: {str(e)}")
    
    def add_todo_item(self, todo_text):
        """Add a new todo item"""
        try:
            logger.info(f"Adding todo item: {todo_text}")
            
            # Use the specific control identifiers discovered from the window
            try:
                # Get the text input field using auto_id
                input_field = self.main_window.child_window(auto_id="txtTask", control_type="System.Windows.Forms.TextBox")
                logger.info("Found input field using auto_id: txtTask")
            except Exception as e:
                logger.error(f"Could not find input field: {str(e)}")
                return False
            
            # Clear and enter text
            input_field.set_focus()
            input_field.set_text("")  # Clear first
            input_field.type_keys(todo_text)
            logger.info(f"Entered text: {todo_text}")
            
            # Find and click the Add Task button using auto_id
            try:
                add_button = self.main_window.child_window(auto_id="btnAdd", control_type="System.Windows.Forms.Button")
                add_button.click()
                logger.info(f"Successfully added todo: {todo_text}")
                time.sleep(0.5)  # Small delay for UI update
                
                # Handle any dialogs that might appear
                self.handle_dialogs()
                
                return True
            except Exception as e:
                logger.error(f"Could not click Add Task button: {str(e)}")
                # Try pressing Enter as fallback
                try:
                    input_field.type_keys("{ENTER}")
                    logger.info(f"Added todo using Enter key: {todo_text}")
                    time.sleep(0.5)
                    
                    # Handle any dialogs that might appear
                    self.handle_dialogs()
                    
                    return True
                except Exception as e2:
                    logger.error(f"Enter key fallback failed: {str(e2)}")
                    return False
                
        except Exception as e:
            logger.error(f"Error adding todo item: {str(e)}")
            return False
    
    def get_todo_list(self):
        """Get list of current todo items"""
        try:
            # Use the specific CheckedListBox control identified
            todo_list = self.main_window.child_window(auto_id="clbTasks", control_type="System.Windows.Forms.CheckedListBox")
            
            # Get all items from the CheckedListBox using texts() method
            items = []
            try:
                # Get all text items
                all_texts = todo_list.texts()
                item_count = todo_list.item_count()
                
                logger.info(f"Found {item_count} items using item_count(), texts: {all_texts}")
                
                # Filter out empty strings and return as simple strings
                valid_texts = [text.strip() for text in all_texts if text.strip()]
                
                # Return only the first item_count items to match actual list size
                return valid_texts[:item_count] if item_count > 0 else valid_texts
                
            except Exception as e:
                logger.error(f"Error reading list items: {str(e)}")
                return []
            
        except Exception as e:
            logger.error(f"Error getting todo list: {str(e)}")
            return []
    
    def mark_todo_complete(self, item_index):
        """Mark a todo item as complete by checking it"""
        try:
            # Check if index is valid first
            todo_list = self.main_window.child_window(auto_id="clbTasks", control_type="System.Windows.Forms.CheckedListBox")
            item_count = todo_list.item_count()
            
            if item_index < 0 or item_index >= item_count:
                logger.warning(f"Invalid index {item_index}, item count is {item_count}")
                return False
            
            # Activate the window first to ensure it has focus
            try:
                self.main_window.set_focus()
                self.main_window.restore()  # Restore if minimized
                time.sleep(0.3)
                logger.info("Activated TodoApp window")
            except Exception as focus_error:
                logger.warning(f"Could not activate window: {focus_error}")
            
            # Method 1: Click directly on the checkbox square
            try:
                item_rect = todo_list.rectangle()
                if item_count > 0:
                    item_height = item_rect.height() // item_count
                    click_y = item_rect.top + (item_index * item_height) + (item_height // 2)
                    click_x = item_rect.left + 15  # Click directly on the checkbox square
                    
                    # Ensure the control has focus
                    todo_list.set_focus()
                    time.sleep(0.2)
                    
                    # Single click on checkbox
                    todo_list.click_input(coords=(click_x, click_y))
                    time.sleep(0.5)  # Wait for UI update
                    
                    # Add to our tracking set
                    self.checked_items.add(item_index)
                    logger.info(f"Marked todo item {item_index} as complete using checkbox click")
                    return True
                        
            except Exception as e1:
                logger.warning(f"Double-click failed: {str(e1)}")
            
            # Method 2: Try different checkbox positions
            try:
                item_rect = todo_list.rectangle()
                if item_count > 0:
                    item_height = item_rect.height() // item_count
                    click_y = item_rect.top + (item_index * item_height) + (item_height // 2)
                    
                    # Try multiple X positions for the checkbox
                    checkbox_positions = [10, 12, 15, 18, 20]
                    
                    for click_x_offset in checkbox_positions:
                        click_x = item_rect.left + click_x_offset
                        
                        # Ensure the control has focus
                        todo_list.set_focus()
                        time.sleep(0.1)
                        
                        # Single click on checkbox
                        todo_list.click_input(coords=(click_x, click_y))
                        time.sleep(0.3)
                        
                        logger.info(f"Tried clicking at offset {click_x_offset}")
                    
                    # Add to our tracking set
                    self.checked_items.add(item_index)
                    logger.info(f"Marked todo item {item_index} as complete using multiple checkbox positions")
                    return True
                        
            except Exception as e2:
                logger.warning(f"Two clicks method failed: {str(e2)}")
            
            # Method 3: Fallback - select and use space key
            try:
                todo_list.set_focus()
                time.sleep(0.2)
                todo_list.select(item_index)
                time.sleep(0.2)
                todo_list.type_keys(" ")
                time.sleep(0.3)
                
                # Add to our tracking set
                self.checked_items.add(item_index)
                logger.info(f"Marked todo item {item_index} as complete using space key")
                return True
                        
            except Exception as e3:
                logger.warning(f"Space key method failed: {str(e3)}")
                return False
                        
        except Exception as e:
            logger.error(f"Error marking todo complete: {str(e)}")
            return False
    
    def delete_selected_todos(self):
        """Delete selected (checked) todo items"""
        try:
            delete_button = self.main_window.child_window(auto_id="btnDelete", control_type="System.Windows.Forms.Button")
            delete_button.click()
            logger.info("Clicked Delete Selected button")
            time.sleep(0.5)
            
            # Handle any dialogs that might appear
            self.handle_dialogs()
            
            # Clear our tracking set since items were deleted
            self.checked_items.clear()
            
            return True
        except Exception as e:
            logger.error(f"Error deleting selected todos: {str(e)}")
            return False
    
    def handle_dialogs(self):
        """Handle any popup dialogs that might appear"""
        try:
            # Look for common dialog windows
            dialog_titles = ["Info", "Information", "Success", "Error", "Warning"]
            
            for title in dialog_titles:
                try:
                    dialog = self.app.window(title=title)
                    if dialog.exists(timeout=1):
                        logger.info(f"Found dialog: {title}")
                        
                        # Try to find and click OK button
                        try:
                            ok_button = dialog.child_window(title="OK", class_name="Button")
                            if ok_button.exists():
                                ok_button.click()
                                logger.info(f"Clicked OK button in {title} dialog")
                                time.sleep(0.5)
                                return True
                        except:
                            pass
                        
                        # Try other common button names
                        button_names = ["Ok", "Close", "Continue", "Yes"]
                        for btn_name in button_names:
                            try:
                                button = dialog.child_window(title=btn_name, class_name="Button")
                                if button.exists():
                                    button.click()
                                    logger.info(f"Clicked {btn_name} button in {title} dialog")
                                    time.sleep(0.5)
                                    return True
                            except:
                                continue
                        
                        # If no button found, try pressing Enter
                        try:
                            dialog.type_keys("{ENTER}")
                            logger.info(f"Pressed Enter to close {title} dialog")
                            time.sleep(0.5)
                            return True
                        except:
                            pass
                            
                except:
                    continue
            
            # Return True if no dialogs found (successful completion)
            return True
            
        except Exception as e:
            logger.warning(f"Error handling dialogs: {str(e)}")
            return True  # Return True even on error to not fail tests
    
    def close_app(self):
        """Close the TodoApp application"""
        try:
            # Handle any open dialogs first
            self.handle_dialogs()
            
            if self.main_window:
                self.main_window.close()
                logger.info("TodoApp closed successfully")
                return True
            else:
                logger.warning("No main window to close")
                return True  # Still consider it successful if no window exists
        except Exception as e:
            logger.error(f"Error closing app: {str(e)}")
            return False

def main():
    """Main function to demonstrate TodoApp automation"""
    automator = TodoAppAutomator()
    
    try:
        # Launch the application
        if not automator.launch_app():
            return
        
        # Print window information for debugging
        automator.print_window_info()
        
        # Wait a moment for UI to be ready
        time.sleep(2)
        
        # Add some sample todo items
        sample_todos = [
            "Complete project documentation",
            "Review code changes",
            "Update unit tests",
            "Deploy to production"
        ]
        
        for todo in sample_todos:
            automator.add_todo_item(todo)
            time.sleep(1)  # Small delay between additions
        
        # Get and display current todo list
        todos = automator.get_todo_list()
        if todos:
            logger.info("Current todo items:")
            for i, todo in enumerate(todos, 1):
                logger.info(f"{i}. {todo}")
        
        # Keep the app open for manual inspection
        logger.info("Automation complete. Press Ctrl+C to close the app.")
        input("Press Enter to close the application...")
        
    except KeyboardInterrupt:
        logger.info("Automation interrupted by user")
    except Exception as e:
        logger.error(f"Automation failed: {str(e)}")
    finally:
        automator.close_app()

if __name__ == "__main__":
    main()
