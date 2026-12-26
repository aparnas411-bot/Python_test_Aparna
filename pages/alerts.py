from playwright.sync_api import Page
class Alerts:
    def __init__(self,page:Page):
        self.page=page
        self.simple_alert=page.locator("[id=\"alertButton\"]")
        self.confirm_alert = page.locator("[id=\"confirmButton\"]")
        self.prompt_alert = page.locator("[id=\"promtButton\"]")

    
    def click_alertbtn(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.simple_alert.click()

    def click_confirmalert(self):
        self.page.once("dialog",lambda dialog:dialog.dismiss())
        self.confirm_alert.click()

    def click_promptalert(self):
        self.page.once("dialog",lambda dialog:dialog.accept("testing"))
        self.prompt_alert.click()
