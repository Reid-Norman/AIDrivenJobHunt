import lint_skills


def test_plugin_skills_are_consistent():
    assert lint_skills.lint(lint_skills.DEFAULT_PLUGIN) == []
