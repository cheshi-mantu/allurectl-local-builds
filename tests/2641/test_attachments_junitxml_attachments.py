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
@allure.title("Sending JUnit XML and PNG attachments")
def test_attach_junitxml_attachments():
    with allure.step("JUnit XML with attachment"):
        allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "TEST-attachments.xml"), name="JUnitXML", attachment_type=attachment_type.XML)
        allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "screenshot.png"), name="JUnitXML file attachment", attachment_type=attachment_type.PNG)

    resources_dir = os.path.join(os.path.dirname(__file__), "..", "resources")
    results_dir = os.path.join(os.path.dirname(__file__), "..", "..", "allure-results")
    os.makedirs(results_dir, exist_ok=True)
    for file_name in ("TEST-attachments.xml", "screenshot.png"):
        shutil.copy(os.path.join(resources_dir, file_name), results_dir)

