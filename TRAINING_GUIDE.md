# Playwright BDD Python - Beginner Training Guide

**Repository:** https://github.com/sureka-mariyan/Python_test_Aparna  
**Also available at:** https://github.com/aparnas411-bot/Python_test_Aparna  
**Author:** sureka-mariyan  
**Last Updated:** December 2026

---

## Table of Contents

1. [What is This Project?](#1-what-is-this-project)
2. [Tools and Technologies Used](#2-tools-and-technologies-used)
3. [Project Folder Structure](#3-project-folder-structure)
4. [Setting Up the Project](#4-setting-up-the-project)
5. [Understanding BDD and Gherkin Feature Files](#5-understanding-bdd-and-gherkin-feature-files)
6. [Page Object Model POM](#6-page-object-model-pom)
7. [Step Definitions](#7-step-definitions)
8. [Locators - How to Find Elements](#8-locators---how-to-find-elements)
9. [Browser Actions](#9-browser-actions)
10. [Textbox Actions](#10-textbox-actions)
11. [Radio Buttons and Checkboxes](#11-radio-buttons-and-checkboxes)
12. [File Upload and Download](#12-file-upload-and-download)
13. [Drag and Drop](#13-drag-and-drop)
14. [Mouse Over Hover](#14-mouse-over-hover)
15. [Handling Alerts and Pop-ups](#15-handling-alerts-and-pop-ups)
16. [Button Clicks and Error Handling](#16-button-clicks-and-error-handling)
17. [Assertions Hard vs Soft](#17-assertions-hard-vs-soft)
18. [Data-Driven Testing with Excel](#18-data-driven-testing-with-excel)
19. [Utilities Utils Class](#19-utilities-utils-class)
20. [conftest.py Shared Fixtures](#20-conftestpy-shared-fixtures)
21. [pytest.ini Configuration](#21-pytestini-configuration)
22. [Running the Tests](#22-running-the-tests)
23. [Project Flow End to End](#23-project-flow-end-to-end)
24. [Quick Reference Cheat Sheet](#24-quick-reference-cheat-sheet)

---

## 1. What is This Project?

This project is an **automated UI testing framework** built using:

- **Python** - the programming language
- **Playwright** - a tool that controls a real web browser (like Chrome) automatically
- **pytest-bdd** - lets us write tests in plain English using BDD (Behaviour Driven Development)

### What does automated testing mean?

Instead of a person manually opening a browser, clicking buttons, and checking results - this code does all of that **automatically**. It opens a browser, navigates to websites, fills forms, clicks buttons, and checks if things work correctly.

### What is BDD?

BDD means writing test cases in plain English so that **everyone** (developers, testers, business people) can understand what is being tested. Example:

```gherkin
Given I navigate to a webpage "https://demoqa.com/text-box"
Then I enter all details "Aparna" "aparna1234@gmail.com" "House 12, JNagar" "House 23, ABC road"
```

This reads like a real sentence - no coding knowledge needed!

---

## 2. Tools and Technologies Used

| Tool | What it does | Version |
|------|-------------|--------|
| **Python** | Programming language | 3.12 |
| **Playwright** | Automates browser actions | 1.63.0 |
| **pytest** | Runs the tests | 9.1.1 |
| **pytest-bdd** | Connects plain English steps to Python code | 8.1.0 |
| **pytest-playwright** | Connects pytest with Playwright | 0.9.0 |
| **pytest-check** | Soft assertions (non-stopping checks) | 2.9.1 |
| **pytest-html** | Generates HTML test reports | latest |
| **openpyxl** | Reads data from Excel files | 3.1.5 |

All dependencies are listed in `requirements.txt`:
```bash
pip3 install -r requirements.txt
```

---

## 3. Project Folder Structure

```
Python_test_Aparna/
+-- feature/                       <- Plain English test scenarios
|   +-- browser_actions.feature    <- All UI interaction scenarios
|   +-- sauce_demo.feature         <- E-commerce login scenario
|   +-- home_loan.feature          <- Home loan calculator scenario
+-- pages/                         <- Page Object Model classes
|   +-- textbox.py                 <- TextBox page interactions
|   +-- registration.py            <- Registration form interactions
|   +-- alerts.py                  <- Alert/popup handling
|   +-- button.py                  <- Button click interactions
|   +-- download.py                <- File upload/download actions
|   +-- draganddrop.py             <- Drag and drop actions
|   +-- mouseover.py               <- Mouse hover actions
|   +-- saucedemo.py               <- SauceDemo e-commerce page
|   +-- home_loan.py               <- Home loan calculator page
+-- steps/                         <- Step definitions (feature <-> Python bridge)
|   +-- browser_actions_steps.py   <- Navigation steps
|   +-- textbox_steps.py           <- Textbox steps
|   +-- registration_steps.py      <- Radio/checkbox/dropdown steps
|   +-- button_steps.py            <- Button click steps
|   +-- download_steps.py          <- Upload/download steps
|   +-- drag_drop_steps.py         <- Drag and drop steps
|   +-- mouserover_steps.py        <- Mouse over steps
|   +-- alerts_steps.py            <- Alert steps
|   +-- saucedemo_steps.py         <- SauceDemo login steps
+-- tests/                         <- Test entry point files
|   +-- test_browser_actions.py    <- Runs browser_actions.feature
|   +-- test_excel.py              <- Runs sauce_demo.feature with Excel data
+-- utils/                         <- Reusable helper classes
|   +-- utils.py                   <- Browser navigation helpers
|   +-- excel_rewrite.py           <- Reads test data from Excel
+-- test_data/                     <- External test data
|   +-- sample_data.xlsx           <- Login credentials for data-driven tests
+-- Data/                          <- Files used for upload testing
+-- Download/                      <- Downloaded files during tests
+-- Screenshot/                    <- Failure screenshots
+-- conftest.py                    <- Shared pytest fixtures
+-- pytest.ini                     <- pytest configuration
+-- requirements.txt              <- All Python dependencies
+-- .gitignore                     <- Files excluded from Git
```

| Folder | Purpose |
|--------|---------|
| `feature/` | **What** we test - plain English |
| `pages/` | **How** we interact with the page |
| `steps/` | **Bridge** between English and Python |
| `tests/` | **Launcher** that runs everything |
| `utils/` | **Shared helper tools** |

---

## 4. Setting Up the Project

**Step 1 - Check Python is installed:**
```bash
python3 --version
```

**Step 2 - Clone the Repository:**
```bash
git clone https://github.com/sureka-mariyan/Python_test_Aparna.git
cd Python_test_Aparna
```

**Step 3 - Install All Dependencies:**
```bash
pip3 install -r requirements.txt
```

**Step 4 - Install Playwright Browsers:**
```bash
python3 -m playwright install chromium
```
> Playwright downloads actual browser files the first time. This is needed only once.

**Step 5 - Run All Tests:**
```bash
python3 -m pytest tests/ -v
```
You should see **11 tests PASS**.

---

## 5. Understanding BDD and Gherkin Feature Files

### What is a Feature File?

A feature file (`.feature`) is a plain text file written in **Gherkin syntax**. It describes test scenarios in a human-readable way.

### Key Gherkin Keywords

| Keyword | Meaning |
|---------|--------|
| `Feature:` | The name of the feature being tested |
| `Scenario:` | A single test case |
| `Given` | The starting condition / setup |
| `When` | The action being performed |
| `Then` | The expected result / verification |
| `And` | Continues a Given / When / Then |
| `@tagname` | A tag to group or filter scenarios |
| `#` | A comment (the line is ignored) |

### Example from `feature/browser_actions.feature`

```gherkin
Feature: Browser Actions

  Scenario: Open Playwright website
    Given I open the Playwright website
    Then the page title should contain "Playwright"

  @textbox
  Scenario: Textbox Actions
    Given I navigate to a webpage "https://demoqa.com/text-box"
    Then I enter all details "Aparna" "aparna1234@gmail.com" "House 12, JNagar" "House 23,ABC road"
```

### What are Tags?

Tags like `@textbox`, `@radio`, `@alerts` allow you to run only specific tests:

```bash
# Run only textbox tests
python3 -m pytest tests/ -v -m textbox

# Run only alert tests
python3 -m pytest tests/ -v -m alerts
```

### What are Parameters in Feature Files?

Values in **double quotes** are parameters passed into the step:

```gherkin
Given I navigate to a webpage "https://demoqa.com/text-box"
```
Here `"https://demoqa.com/text-box"` is passed as a variable `url` to the Python step function.

---

## 6. Page Object Model POM

### What is POM?

The **Page Object Model** is a design pattern where each webpage's elements and actions are stored in a **separate Python class**. This makes tests easier to read, easier to maintain, and reusable across multiple tests.

### Structure of a Page Class

Every page class follows the same pattern:

```python
from playwright.sync_api import Page

class TextBox:

    # 1. __init__: Defines all the web elements (locators) on the page
    def __init__(self, page: Page):
        self.page = page
        self.fullname = page.locator('[id="userName"]')
        self.email = page.locator('[id="userEmail"]')
        self.currentAddress = page.get_by_role("textbox", name="Current Address")
        self.permenantAddress = page.locator('[id="permanentAddress"]')

    # 2. Methods: Actions performed on this page
    def add_text(self, fname, email, caddress, paddress):
        self.fullname.fill(fname)
        self.email.fill(email)
        self.currentAddress.fill(caddress)
        self.permenantAddress.fill(paddress)
```

### Key Idea
- `__init__` stores all element locators as class attributes
- Methods perform actions using those elements

### All Page Classes in This Project

| File | Class | Webpage |
|------|-------|---------|
| `pages/textbox.py` | `TextBox` | https://demoqa.com/text-box |
| `pages/registration.py` | `Registration` | https://demoqa.com/automation-practice-form |
| `pages/alerts.py` | `Alerts` | https://demoqa.com/alerts |
| `pages/button.py` | `Button` | https://demoqa.com/buttons |
| `pages/download.py` | `Download` | https://demoqa.com/upload-download |
| `pages/draganddrop.py` | `DragandDrop` | https://demoqa.com/droppable |
| `pages/mouseover.py` | `MouseOver` | http://uitestingplayground.com/mouseover |
| `pages/saucedemo.py` | `SauceDemo` | https://www.saucedemo.com |
| `pages/home_loan.py` | `HomeLoan` | https://www.anz.com.au |

---

## 7. Step Definitions

### What are Step Definitions?

Step definitions are Python functions **connected to Gherkin sentences** using decorators like `@given`, `@then`.

When pytest-bdd sees:
```gherkin
Then I enter all details "Aparna" "aparna1234@gmail.com" "House 12, JNagar" "House 23,ABC road"
```

It looks for a Python function decorated with the matching text:
```python
@then(parsers.parse('I enter all details "{fname}" "{email}" "{caddress}" "{paddress}"'))
def enter_details(page: Page, fname, email, caddress, paddress):
    textbox_obj = TextBox(page)
    textbox_obj.add_text(fname, email, caddress, paddress)
```

### Decorators Used

| Decorator | Used for |
|-----------|----------|
| `@given(...)` | Setup / precondition steps |
| `@then(...)` | Action or verification steps |
| `parsers.parse(...)` | Wraps the string when it has `"{parameters}"` |

### The `page` Parameter

Every step function receives `page` as an argument. This is a **Playwright fixture** automatically provided by `pytest-playwright` - it represents the browser tab.

---

## 8. Locators - How to Find Elements

A **locator** is how Playwright finds a specific element (button, textbox, link, etc.) on the webpage.

### 1. By ID (most reliable)
```python
page.locator('[id="userName"]')
page.locator('[id="alertButton"]')
```
> Finds the element whose `id` attribute matches.

### 2. By Role (recommended - accessible)
```python
page.get_by_role("button", name="Double Click Me")
page.get_by_role("textbox", name="Current Address")
page.get_by_role("checkbox", name="Sports")
```
> Finds elements by their ARIA role and their label.

### 3. By Text
```python
page.get_by_text("Male", exact=True)   # exact=True means exact match
page.get_by_text("Female")
```
> Finds elements that contain specific text.

### 4. By Attribute (CSS Selector)
```python
page.locator('[value="Other"]')
page.locator('[data-test="item-5-title-link"]')
page.locator('[id="downloadButton"]')
```
> Finds elements whose HTML attribute matches the value.

### 5. Chained Locators (find inside a parent)
```python
page.locator('[id="droppable"]').get_by_text("Drop Here", exact=True)
page.get_by_role("tabpanel", name="Simple").get_by_text("Drag Me")
```
> First find a parent, then search for a child within it.

### 6. By Label
```python
page.get_by_label("Number of dependants").select_option("0")
```
> Finds form inputs by their associated label text.

---

## 9. Browser Actions

**Files:** `steps/browser_actions_steps.py` + `utils/utils.py`

### Opening a URL
```python
page.goto("https://playwright.dev/")
```

### Utils class - Reusable browser actions
```python
class Utils:
    def __init__(self, page: Page):
        self.page = page

    def launchUrl(self, url):
        self.page.goto(url)       # Navigate to a URL

    def go_back1(self):
        self.page.go_back()       # Click browser Back button

    def go_forward1(self):
        self.page.go_forward()    # Click browser Forward button

    def reload_page(self):
        self.page.reload()        # Refresh the page

    def close_page(self):
        self.page.close()         # Close the browser tab
```

### Verifying Page Title
```python
import re
expect(page).to_have_title(re.compile("Playwright"))
```
> `re.compile()` creates a pattern match - this passes if the title **contains** 'Playwright'.

---

## 10. Textbox Actions

**Files:** `pages/textbox.py`, `steps/textbox_steps.py`  
**Website:** https://demoqa.com/text-box

```python
# Fill text into a textbox
self.fullname.fill("Aparna")

# Clear a textbox
self.permenantAddress.clear()

# Click on a textbox
self.currentAddress.click()

# Keyboard shortcuts
self.currentAddress.press("Control+A")    # Select all text
self.currentAddress.press("Control+C")    # Copy
self.permenantAddress.press("Control+V")  # Paste

# Focus and un-focus an element
self.fullname.focus()
self.fullname.blur()
```

### What this test does:
1. Opens the text-box page
2. Fills in name, email, current address and permanent address
3. Clears the permanent address field
4. Copies current address and pastes into permanent address
5. Uses soft assertions to verify the page title

---

## 11. Radio Buttons and Checkboxes

**Files:** `pages/registration.py`, `steps/registration_steps.py`  
**Website:** https://demoqa.com/automation-practice-form

### Radio Buttons
```python
# Select a radio button
self.gender_male.check()

# Locators for radio options
self.gender_male   = page.get_by_text("Male", exact=True)
self.gender_female = page.get_by_text("Female")
self.gender_other  = page.locator('[value="Other"]')
```

### Checkboxes
```python
# Check a checkbox
self.sports.check()

# Locators for checkboxes
self.sports  = page.get_by_role("checkbox", name="Sports")
self.reading = page.get_by_role("checkbox", name="Reading")
self.music   = page.get_by_role("checkbox", name="Music")
```

### Scrolling to an Element
```python
# Scroll into view before interacting
self.submit_btn.scroll_into_view_if_needed()
```

### Dropdown
```python
# Click to open the dropdown, then click the option
self.state.click(force=True)        # Open dropdown
self.state_value.click(force=True)  # Select 'Haryana'
```
> `force=True` bypasses visibility checks - useful for styled dropdowns.

---

## 12. File Upload and Download

**Files:** `pages/download.py`, `steps/download_steps.py`  
**Website:** https://demoqa.com/upload-download

### File Upload
```python
# Directly set the file on the input element
self.upload_file.set_input_files("Data/sauce_demo.feature")
```
> No OS file dialog needed - Playwright handles it programmatically!

### File Download
```python
def download_file(self):
    # 1. Set up a listener BEFORE clicking download
    with self.page.expect_download() as download_info:
        self.download_btn.click()   # Triggers the download

    # 2. Get the downloaded file object
    download = download_info.value

    # 3. Get file extension (.jpg, .pdf, etc.)
    extension = Path(download.suggested_filename).suffix

    # 4. Create unique filename using timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"download_{timestamp}{extension}"

    # 5. Create Download folder if not exists
    download_folder = Path("Download")
    download_folder.mkdir(exist_ok=True)

    # 6. Save the file
    download.save_as(f"Download/{file_name}")

    # 7. Remove the file after verification (cleanup)
    file_path = Path("Download") / file_name
    os.remove(file_path)
```

### Key Concept: `expect_download()`
The `with self.page.expect_download() as download_info:` block acts like a **listener** - it waits and captures the file download event, giving you access to the file object to save it wherever you want.

---

## 13. Drag and Drop

**Files:** `pages/draganddrop.py`, `steps/drag_drop_steps.py`  
**Website:** https://demoqa.com/droppable

```python
class DragandDrop:
    def __init__(self, page: Page):
        # Element to drag FROM
        self.simpledrag = page.get_by_role("tabpanel", name="Simple").get_by_text("Drag Me")
        # Element to drop TO
        self.simpledrop = page.locator('[id="droppable"]').get_by_text("Drop Here", exact=True)

    def drag_drop(self):
        self.simpledrag.drag_to(self.simpledrop)
```

### Key Concept: `drag_to()`
`.drag_to(target)` automatically handles the full drag-and-drop sequence:
1. Mouse down on source element
2. Move to target element
3. Mouse up on target element

---

## 14. Mouse Over Hover

**Files:** `pages/mouseover.py`, `steps/mouserover_steps.py`  
**Website:** http://uitestingplayground.com/mouseover

```python
class MouseOver:
    def __init__(self, page: Page):
        self.clickme    = page.get_by_text("Click me")
        self.linkButton = page.get_by_text("Link Button")

    def mouse_over(self):
        self.clickme.hover()     # Move mouse over 'Click me'
        self.linkButton.hover()  # Move mouse over 'Link Button'
```

### Key Concept: `.hover()`
`.hover()` simulates moving the mouse cursor over an element without clicking. Useful for:
- Testing tooltip appearances
- Testing navigation menus that expand on hover
- Testing elements that change style when hovered

---

## 15. Handling Alerts and Pop-ups

**Files:** `pages/alerts.py`, `steps/alerts_steps.py`  
**Website:** https://demoqa.com/alerts

Browsers have 3 types of dialogs:

| Alert Type | What it shows | How to handle |
|-----------|---------------|--------------|
| **Simple Alert** | Message + OK button | `dialog.accept()` |
| **Confirm Alert** | Message + OK + Cancel | `dialog.dismiss()` for Cancel, `dialog.accept()` for OK |
| **Prompt Alert** | Message + Text input + OK + Cancel | `dialog.accept("your text")` |

```python
def click_alertbtn(self):
    # Register a one-time listener that accepts the alert when it appears
    self.page.once("dialog", lambda dialog: dialog.accept())
    self.simple_alert.click()   # This triggers the alert

def click_confirmalert(self):
    # Dismiss (Cancel) the confirm dialog
    self.page.once("dialog", lambda dialog: dialog.dismiss())
    self.confirm_alert.click()

def click_promptalert(self):
    # Accept the prompt with input text 'testing'
    self.page.once("dialog", lambda dialog: dialog.accept("testing"))
    self.prompt_alert.click()
```

### Key Concept: `page.once("dialog", ...)`
- `page.once(...)` registers a **one-time event listener**
- It fires **when** the dialog appears
- It **must be registered BEFORE** the action that triggers the alert
- `lambda dialog: dialog.accept()` is a short inline function that handles the dialog

---

## 16. Button Clicks and Error Handling

**Files:** `pages/button.py`, `steps/button_steps.py`  
**Website:** https://demoqa.com/buttons

### Types of Click Actions
```python
# Single left click
self.clickme.click()

# Double click
self.doubleClickme.dblclick()

# Right click
self.rightClickme.click(button="right")
```

### Error Handling Patterns

This project demonstrates 4 types of error handling:

#### 1. Timeout Error - Element not found
```python
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

def test_click(self):
    try:
        self.testclick.click()
        print("Button click successfully")
    except PlaywrightTimeoutError:
        print("Button not found - taking screenshot")
        self.page.screenshot(path="Screenshot/failure.png")
        raise   # Re-raise so the test still fails
```

#### 2. Playwright Error - Wrong action on element
```python
from playwright.sync_api import Error as PlaywrightError

def test_error(self):
    try:
        self.clickme.check()   # .check() on a button is invalid!
    except PlaywrightError as E:
        print(f"Error Details: {E}")
        raise
```

#### 3. Assertion Error - Expected vs Actual mismatch
```python
def title_fail(self):
    try:
        actual_title   = self.page.title()
        expected_title = "Test Page"
        assert actual_title == expected_title, f"expected: {expected_title}, actual: {actual_title}"
    except AssertionError as E:
        print(f"Error Details: {E}")
        raise
```

### Why use `raise`?
After catching an error and logging it, `raise` re-throws the exception so the **test still fails** (is marked FAILED). Without `raise`, pytest would think the test passed.

---

## 17. Assertions Hard vs Soft

**Files:** `pages/textbox.py`, `pages/saucedemo.py`

Assertions verify that the actual result matches the expected result.

### Hard Assertions (using Playwright's `expect`)
Hard assertions **stop the test immediately** if they fail.

```python
from playwright.sync_api import expect
import re

# Page MUST have this title
expect(page).to_have_title("Swag Labs")

# Page must NOT have this title
expect(page).not_to_have_title("test")

# Element must have this text
expect(self.cart_count).to_have_text("3")

# Title must match a regex pattern
expect(page).to_have_title(re.compile("Playwright"))

# Element must NOT have this attribute
expect(self.permenantAddress).not_to_have_attribute("role", "link")
```

### Soft Assertions (using `pytest-check`)
Soft assertions **do NOT stop the test** when they fail - the test continues and all failures are reported at the end.

```python
import pytest_check as check

page_title = self.page.title()
check.not_equal(page_title, "test")  # Test continues even if this fails
```

### When to use which?

| Use Hard Assert when... | Use Soft Assert when... |
|------------------------|------------------------|
| A failure means the rest of the test is pointless | You want to collect ALL failures in one run |
| e.g. Login must succeed before testing cart | e.g. Checking multiple field values on a page |

---

## 18. Data-Driven Testing with Excel

**Files:** `utils/excel_rewrite.py`, `conftest.py`, `tests/test_excel.py`, `test_data/sample_data.xlsx`

Data-driven testing means running the **same test with multiple sets of data** - in this case, different login credentials from an Excel file.

### The Excel File (`test_data/sample_data.xlsx`)

| username | password |
|----------|----------|
| username1 | password1 |
| username2 | passowrd2 |
| username3 | password3 |

### Step 1 - Read Excel (`utils/excel_rewrite.py`)
```python
from openpyxl import load_workbook
from pathlib import Path

EXCEL_PATH = Path(__file__).resolve().parent.parent / "test_data" / "sample_data.xlsx"

def read_excel():
    workbook = load_workbook(EXCEL_PATH, data_only=True, read_only=True)
    sheet = workbook.active

    # Read header row: ['username', 'password']
    headers = [cell.value for cell in sheet[1]]

    test_data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        if all(value is None for value in row):
            continue
        record = dict(zip(headers, row))  # {'username': 'username1', 'password': 'password1'}
        test_data.append(record)

    workbook.close()
    return test_data
    # Returns: [{'username': 'username1', 'password': 'password1'}, ...]
```

### Step 2 - Share via Fixture (`conftest.py`)
```python
import pytest

@pytest.fixture
def test_data(request):
    return request.param  # Returns the current parameter value
```

### Step 3 - Parametrize the Test (`tests/test_excel.py`)
```python
import pytest
from pytest_bdd import scenario
from utils.excel_rewrite import read_excel

@pytest.mark.parametrize(
    "test_data",         # Name of the fixture
    read_excel(),        # List of rows from Excel
    indirect=True,       # Pass through the fixture
    ids=lambda data: data["username"],  # Test name = username
)
@scenario("../feature/sauce_demo.feature", "Sauce Demo")
def test_sauce_demo(test_data):
    pass
```

### Step 4 - Use in Step (`steps/saucedemo_steps.py`)
```python
@then('I login to the application with the credentials')
def enter_login_details(page: Page, test_data):
    saucedemo_obj = SauceDemo(page)
    saucedemo_obj.login(test_data["username"], test_data["password"])
```

### Result
This creates **3 separate test runs** automatically:
```
test_sauce_demo[username1]  <- runs with username1 / password1
test_sauce_demo[username2]  <- runs with username2 / passowrd2
test_sauce_demo[username3]  <- runs with username3 / password3
```

---

## 19. Utilities Utils Class

**File:** `utils/utils.py`

The `Utils` class is a **reusable helper** that wraps common Playwright browser actions. Any step or page can use it.

```python
from playwright.sync_api import Page

class Utils:
    def __init__(self, page: Page):
        self.page = page

    def launchUrl(self, url):
        self.page.goto(url)       # Navigate to URL

    def go_back1(self):
        self.page.go_back()       # Browser back

    def go_forward1(self):
        self.page.go_forward()    # Browser forward

    def reload_page(self):
        self.page.reload()        # Refresh page

    def close_page(self):
        self.page.close()         # Close tab
```

### How it is used in steps:
```python
@given(parsers.parse('I navigate to a webpage "{url}"'))
def navigate_url(page: Page, url):
    utils_obj = Utils(page)       # Create Utils instance
    utils_obj.launchUrl(url)      # Call the method
```

### Why use a Utils class instead of calling `page.goto()` directly?
If you need to change how navigation works (e.g., add waiting, logging, or error handling), you only change it **in one place** (the Utils class), and all tests automatically get the update.

---

## 20. conftest.py Shared Fixtures

**File:** `conftest.py`

`conftest.py` is a special pytest file that provides **shared fixtures** available to ALL tests automatically - no imports needed.

```python
import pytest
from utils.excel_rewrite import read_excel

@pytest.fixture
def test_data(request):
    return request.param
```

### What is a Fixture?
A fixture is a function that **provides data or setup** to test functions. The `test_data` fixture:
- Is called with `indirect=True` in the parametrize decorator
- Receives `request.param` - which is the current row of Excel data
- Returns it to the step function that needs `test_data`

### The `page` Fixture
The `page: Page` in every step function is **provided automatically by `pytest-playwright`** - you do not need to define it. It represents the browser tab.

---

## 21. pytest.ini Configuration

**File:** `pytest.ini`

This file configures how pytest behaves for this project.

```ini
[pytest]
testpaths = tests          <- Only look for tests inside the 'tests/' folder
python_files = test_*.py   <- Only run files that start with 'test_'

markers =
    textbox: marks tests related to textbox actions
    radio: marks tests related to radio button actions
    fileupload: marks tests related to file upload actions
    filedownload: marks tests related to file download actions
    dragdrop: marks tests related to drag and drop actions
    mouseover: marks tests related to mouse over actions
    alerts: marks tests related to alert handling
    button: marks tests related to button click actions
    dropdown: marks tests related to dropdown actions
```

### Run by marker:
```bash
python3 -m pytest tests/ -v -m alerts
python3 -m pytest tests/ -v -m "textbox or radio"
```

---

## 22. Running the Tests

### Run All Tests
```bash
python3 -m pytest tests/ -v
```

### Run a Specific Test File
```bash
python3 -m pytest tests/test_browser_actions.py -v
python3 -m pytest tests/test_excel.py -v
```

### Run by Tag
```bash
python3 -m pytest tests/ -v -m textbox
python3 -m pytest tests/ -v -m alerts
```

### Run a Single Test by Name
```bash
python3 -m pytest tests/test_browser_actions.py::test_open_playwright_website -v
```

### Generate an HTML Report
```bash
python3 -m pytest tests/ -v --html=report.html
```
> Creates a `report.html` file you can open in any browser.

### Run in Headed Mode (see the browser)
```bash
python3 -m pytest tests/ -v --headed
```

### Run in Slow Motion (useful for debugging)
```bash
python3 -m pytest tests/ -v --headed --slowmo=1000
```
> Slows each browser action by 1 second.

### List All Tests Without Running
```bash
python3 -m pytest tests/ --collect-only
```

---

## 23. Project Flow End to End

Here is exactly how the **Textbox test** runs from start to finish:

```
STEP 1: pytest starts and reads pytest.ini -> testpaths = tests
STEP 2: pytest reads tests/test_browser_actions.py
        scenarios('../feature/browser_actions.feature')
STEP 3: pytest-bdd reads the .feature file
        Finds Scenario: Textbox Actions
STEP 4: pytest-bdd matches each step to a step definition
        @given -> steps/browser_actions_steps.py
        @then  -> steps/textbox_steps.py
STEP 5: Step functions execute
        navigate_url() calls Utils(page).launchUrl(url)
        enter_details() creates TextBox(page) and calls add_text(...)
STEP 6: Page Object methods interact with the browser
        page.goto('https://demoqa.com/text-box')
        self.fullname.fill('Aparna')
STEP 7: Test result is reported -> PASSED or FAILED
```

---

## 24. Quick Reference Cheat Sheet

### Playwright Actions

| Action | Code |
|--------|------|
| Go to URL | `page.goto("https://example.com")` |
| Click | `locator.click()` |
| Double click | `locator.dblclick()` |
| Right click | `locator.click(button="right")` |
| Fill text | `locator.fill("text")` |
| Clear | `locator.clear()` |
| Press key | `locator.press("Enter")` |
| Hover | `locator.hover()` |
| Check checkbox/radio | `locator.check()` |
| Select dropdown | `locator.select_option("value")` |
| Upload file | `locator.set_input_files("path/to/file")` |
| Take screenshot | `page.screenshot(path="Screenshot/screen.png")` |
| Scroll into view | `locator.scroll_into_view_if_needed()` |
| Go back | `page.go_back()` |
| Go forward | `page.go_forward()` |
| Reload | `page.reload()` |
| Get page title | `page.title()` |

### Locators

| Type | Code |
|------|------|
| By ID | `page.locator('[id="myId"]')` |
| By attribute | `page.locator('[data-test="myAttr"]')` |
| By role | `page.get_by_role("button", name="Submit")` |
| By text | `page.get_by_text("Click me")` |
| By label | `page.get_by_label("Username")` |

### Assertions

| Assertion | Code |
|-----------|------|
| Page has title | `expect(page).to_have_title("My Title")` |
| Title matches pattern | `expect(page).to_have_title(re.compile("text"))` |
| Element has text | `expect(locator).to_have_text("text")` |
| Soft assert equal | `check.equal(actual, expected)` |
| Soft assert not equal | `check.not_equal(actual, expected)` |

### Run Commands

| Command | Purpose |
|---------|----------|
| `python3 -m pytest tests/ -v` | Run all tests |
| `python3 -m pytest tests/ -v -m textbox` | Run tagged tests |
| `python3 -m pytest tests/ -v --headed` | Run with visible browser |
| `python3 -m pytest tests/ -v --html=report.html` | Generate HTML report |
| `python3 -m pytest tests/ --collect-only` | List all tests |

---

## Summary

| Concept | Covered In |
|---------|------------|
| BDD / Gherkin feature files | `feature/` folder |
| Page Object Model | `pages/` folder |
| Step Definitions | `steps/` folder |
| Locators (ID, Role, Text, Attribute) | All page classes |
| Navigation actions | `utils/utils.py` |
| Form interactions | `pages/textbox.py`, `pages/registration.py` |
| File Upload and Download | `pages/download.py` |
| Drag and Drop | `pages/draganddrop.py` |
| Mouse Hover | `pages/mouseover.py` |
| Alert and Popup Handling | `pages/alerts.py` |
| Error Handling (4 types) | `pages/button.py` |
| Hard and Soft Assertions | `pages/textbox.py`, `pages/saucedemo.py` |
| Data-Driven Testing with Excel | `utils/excel_rewrite.py`, `tests/test_excel.py` |
| Shared Fixtures | `conftest.py` |
| pytest Configuration | `pytest.ini` |

---

*Happy Testing!*
