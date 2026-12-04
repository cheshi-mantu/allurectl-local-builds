import json
import os
import random
import shutil

import allure
from allure import attachment_type
from conftest import _should_fail

@allure.suite("cloud instance")
@allure.story("smoking pytest")
@allure.feature("sending attachments")
@allure.title("Sending ANSI text and PNG attachments")
def test_attach_ansi_text_attachments():
    with allure.step("ANSI text with attachment"):
        allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "ansi-text-console-log.log"), name="ANSIText", attachment_type=attachment_type.TEXT)

