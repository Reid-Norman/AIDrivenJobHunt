"""The generic privacy patterns catch real-looking personal data and allow fictional data."""
import privacy_scan
import pytest


def kinds(text, denylist=()):
    return {kind for _, kind, _ in privacy_scan.scan_text("t", text, list(denylist), [])}


# Built at run time so this file itself passes the privacy scan.
AT, SLASH = "@", "/"


@pytest.mark.parametrize("text,kind", [
    ("reach me at pat.person" + AT + "gmail.com", "email address"),
    ("call (999) 123" + "-4567", "phone number"),
    ("linkedin.com" + SLASH + "in" + SLASH + "pat-person", "LinkedIn profile"),
    ("C:" + "\\Users\\patp\\Documents", "Windows user path"),
    (SLASH + "Users" + SLASH + "patp/notes", "macOS user path"),
    ("folder " + "1AbCdEfGhIjKlMnOp" + "QrStUvWxYz0123456789", "Google file or folder ID"),
])
def test_real_looking_data_is_found(text, kind):
    assert kind in kinds(text)


@pytest.mark.parametrize("text", [
    "jordan@example.com",
    "(555) 555-0142",
    "linkedin.com/in/jordan-example",
    "C:\\Users\\<you>\\Documents",
    "75867898+Reid-Norman@users.noreply.github.com",
])
def test_fictional_and_allowed_data_passes(text):
    assert kinds(text) == set()


def test_denylist_terms_are_found_case_insensitively():
    assert "private denylist term" in kinds("Worked at ACME Widgets", ["acme widgets"])


def test_decorators_in_diffs_are_not_emails():
    assert kinds("+" + AT + "pytest.mark.parametrize") == set()


def test_git_commit_hashes_are_not_drive_ids():
    assert kinds("COMMIT 1268aeafb30f1a4eacb72ebd48b73b46469caee4") == set()


def test_github_service_addresses_are_allowed():
    assert kinds("Signed-off-by: dependabot[bot] <support" + AT + "github.com>") == set()
    assert kinds("GitHub <noreply" + AT + "github.com>") == set()
    assert "email address" in kinds("someone" + AT + "github.com")
