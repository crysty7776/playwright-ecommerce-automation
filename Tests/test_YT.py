import re
from playwright.sync_api import Page, expect
import pytest

@pytest.mark.smoke
def test_video_tutorials_link(page: Page):
    video_tutorials_link = page.locator("header a", has_text="Video Tutorials")

    expect(video_tutorials_link).to_be_visible()
    expect(video_tutorials_link).to_have_attribute(
        "href", re.compile(r"youtube\.com.*AutomationExercise", re.IGNORECASE)
    )