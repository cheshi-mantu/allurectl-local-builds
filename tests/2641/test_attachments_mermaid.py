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
@allure.title("Sending Mermaid diagrams attachments")
def test_attach_mermaid_chart_attachments():
    with allure.step("attachment Mermaid chart with flowchart.mmd"):
        allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "flowchart.mmd"), name="MermaidChart", attachment_type="application/vnd.allure.diagrams.mermaid")
    with allure.step("attachment Mermaid chart with sequence.mmd"):
        allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "sequence.mmd"), name="Sequence MermaidChart", attachment_type="application/vnd.allure.diagrams.mermaid")
    with allure.step("attachment Mermaid chart with invalid.mmd"):
        allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "invalid.mmd"), name="Invalid MermaidChart", attachment_type="application/vnd.allure.diagrams.mermaid")

