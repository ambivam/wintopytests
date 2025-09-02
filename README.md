# TodoApp Automation Testing with Pytest

This project provides comprehensive automation testing for a Windows TodoApp using pywinauto and pytest.

## 📋 Overview

The test suite covers all major TodoApp functionalities:
- Application launch and window connection
- Adding single and multiple todo items
- Retrieving todo lists
- Marking items as complete
- Deleting selected todos
- Dialog handling
- Error handling and state consistency

## 🚀 Quick Start

### Prerequisites
- Windows OS
- Python 3.7+
- TodoApp executable at `C:\todo_pywin\publish\TodoApp.exe`

### Installation

1. **Clone/Download the project**
   ```bash
   cd c:\win_todo_pywinscripts
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🧪 Running Tests

### Basic Test Execution

```bash
# Run all tests with verbose output
python -m pytest test_todo_automation.py -v

# Run tests with detailed output and timing
python -m pytest test_todo_automation.py -v -s --tb=short

# Run specific test method
python -m pytest test_todo_automation.py::TestTodoAppAutomation::test_03_add_single_todo_item -v
```

### Advanced Test Options

```bash
# Generate HTML test report
python -m pytest test_todo_automation.py -v --html=test_report.html --self-contained-html

# Run with coverage report
python -m pytest test_todo_automation.py --cov=todo_automation --cov-report=html

# Run tests and stop on first failure
python -m pytest test_todo_automation.py -x

# Run tests in parallel (install pytest-xdist first)
pip install pytest-xdist
python -m pytest test_todo_automation.py -n auto
```

### Test Categories

```bash
# Run only integration tests
python -m pytest test_todo_automation.py -m integration

# Run only GUI tests
python -m pytest test_todo_automation.py -m gui
```

## 📁 Test Structure

### Test File: `test_todo_automation.py`

The test suite contains 12 individual test methods:

| Test Method | Functionality | Priority |
|-------------|---------------|----------|
| `test_01_launch_application` | App launching | High |
| `test_02_connect_to_window` | Window connection | High |
| `test_03_add_single_todo_item` | Add single todo | High |
| `test_04_add_multiple_todo_items` | Add multiple todos | High |
| `test_05_get_todo_list` | Retrieve todo list | High |
| `test_06_mark_todo_complete_first_item` | Mark first item complete | High |
| `test_07_mark_multiple_todos_complete` | Mark multiple complete | High |
| `test_08_delete_selected_todos` | Delete checked items | High |
| `test_09_handle_dialogs` | Dialog handling | Medium |
| `test_10_application_state_consistency` | State validation | Medium |
| `test_11_error_handling_invalid_index` | Error handling | Medium |
| `test_12_close_application` | App closure | Medium |

### Test Execution Order

Tests are numbered and designed to run sequentially:
1. **Setup Phase**: Launch app and connect to window
2. **Data Entry Phase**: Add todo items
3. **Interaction Phase**: Mark items complete and delete
4. **Validation Phase**: Test error handling and consistency
5. **Cleanup Phase**: Close application

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Set custom TodoApp path
set TODOAPP_PATH=C:\custom\path\TodoApp.exe
```

### Pytest Configuration
The project includes `pytest.ini` with optimized settings:
```ini
[pytest]
testpaths = .
python_files = test_*.py
python_classes = Test*
python_functions = test_*
log_cli = true
log_cli_level = INFO
log_cli_format = %(asctime)s [%(levelname)8s] %(name)s: %(message)s
log_cli_date_format = %Y-%m-%d %H:%M:%S
log_capture = true
log_level = INFO
markers =
    integration: Integration tests
    gui: GUI integration tests
    slow: Slow running tests
```

**Log Configuration Features:**
- Real-time log output during test execution
- Detailed timestamps and log levels
- Captured logs in HTML reports
- INFO level logging for comprehensive debugging

## 📊 Test Results

### Latest Test Run Results
```
====================================================== test session starts ======================================================
platform win32 -- Python 3.13.7, pytest-7.4.0, pluggy-1.5.0
collected 12 items

test_todo_automation.py::TestTodoAppAutomation::test_01_launch_application PASSED                    [  8%]
test_todo_automation.py::TestTodoAppAutomation::test_02_connect_to_window PASSED                     [ 16%]
test_todo_automation.py::TestTodoAppAutomation::test_03_add_single_todo_item PASSED                  [ 25%]
test_todo_automation.py::TestTodoAppAutomation::test_04_add_multiple_todo_items PASSED               [ 33%]
test_todo_automation.py::TestTodoAppAutomation::test_05_get_todo_list PASSED                         [ 41%]
test_todo_automation.py::TestTodoAppAutomation::test_06_mark_todo_complete_first_item PASSED         [ 50%]
test_todo_automation.py::TestTodoAppAutomation::test_07_mark_multiple_todos_complete PASSED          [ 58%]
test_todo_automation.py::TestTodoAppAutomation::test_08_delete_selected_todos PASSED                 [ 66%]
test_todo_automation.py::TestTodoAppAutomation::test_09_handle_dialogs PASSED                        [ 75%]
test_todo_automation.py::TestTodoAppAutomation::test_10_application_state_consistency PASSED         [ 83%]
test_todo_automation.py::TestTodoAppAutomation::test_11_error_handling_invalid_index PASSED          [ 91%]
test_todo_automation.py::TestTodoAppAutomation::test_12_close_application PASSED                     [100%]

=========================================== 12 passed, 0 failed in 78.00s (0:01:18) ===========================================
```

**✅ All 12 tests passing successfully!**

## 📊 Test Reports

### HTML Report with Log Capture
```bash
# Generate HTML report with captured logs (recommended)
python -m pytest test_todo_automation.py -v --html=test_report.html --self-contained-html -s

# Alternative: Generate report without output capture
python -m pytest test_todo_automation.py -v --html=test_report.html --self-contained-html --capture=no
```

The HTML report includes:
- **Test results summary** with pass/fail status
- **Individual test details** with execution steps
- **Captured log output** showing detailed automation steps
- **Execution timing** for performance analysis
- **Environment information** (Python version, platform, packages)

**Log Information Captured:**
- Application launch and window connection details
- Todo item addition confirmations
- Checkbox interaction attempts and results
- Dialog handling activities
- Error messages and debugging information

### Coverage Report
```bash
python -m pytest test_todo_automation.py --cov=todo_automation --cov-report=html
```
Generates coverage report showing:
- Code coverage percentage
- Uncovered lines
- Branch coverage

## 🐛 Troubleshooting

### Common Issues

**1. TodoApp Not Found**
```
Error: Could not connect to TodoApp
Solution: Ensure TodoApp.exe is at C:\todo_pywin\publish\TodoApp.exe
```

**2. Window Focus Issues**
```
Error: Could not click checkbox
Solution: Ensure no other applications are blocking the TodoApp window
```

**3. Timing Issues**
```
Error: Element not found
Solution: Increase wait times in todo_automation.py if needed
```

**4. Permission Errors**
```
Error: Access denied
Solution: Run command prompt as Administrator
```

### Debug Mode

Run tests with debug logging:
```bash
python -m pytest test_todo_automation.py -v -s --log-cli-level=DEBUG
```

### Individual Test Debugging

```bash
# Test specific functionality
python -m pytest test_todo_automation.py::TestTodoAppAutomation::test_03_add_single_todo_item -v -s

# Run with Python debugger
python -m pytest test_todo_automation.py --pdb
```

## 📝 Test Data

### Sample Todo Items
The tests use these sample todo items:
- "Test task from pytest"
- "First pytest task"
- "Second pytest task"
- "Third pytest task"
- "Dialog test task"
- "Consistency test task"

### Expected Behavior
- Items should appear in the CheckedListBox
- Checkboxes should be clickable (tracked internally)
- Delete functionality should clear checked items
- Application should remain stable throughout testing

## 🔄 Continuous Integration

### GitHub Actions Example
```yaml
name: TodoApp Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: windows-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: pip install -r requirements.txt
    - name: Run tests
      run: python -m pytest test_todo_automation.py -v --html=test_report.html
```

## 📚 Additional Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pywinauto Documentation](https://pywinauto.readthedocs.io/)
- [Windows UI Automation](https://docs.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-test`)
3. Add tests following the existing pattern
4. Run test suite to ensure all pass
5. Submit pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.
