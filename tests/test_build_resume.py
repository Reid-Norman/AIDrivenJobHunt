"""The resume builder makes a valid .docx with clean metadata from the example spec."""
import json
import os

import pytest

docx = pytest.importorskip("docx")
import build_resume  # noqa: E402

EXAMPLE = os.path.join(os.path.dirname(build_resume.__file__), "resume-spec-example.json")


def test_example_spec_builds_with_clean_metadata(tmp_path):
    out = tmp_path / "Jordan-Example_Resume.docx"
    with open(EXAMPLE, encoding="utf-8") as f:
        spec = json.load(f)
    build_resume.Builder(spec).build(str(out))
    props = docx.Document(str(out)).core_properties
    expected = spec.get("author") or spec["name"].title()
    assert props.author == expected
    assert props.last_modified_by == expected
    assert props.comments == "" and props.keywords == ""
