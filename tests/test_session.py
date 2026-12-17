from resource_log import session


def test_source_name_and_paths():
    assert session.SOURCE.name == "session-stamp.py"
    assert session.MARKER_NAME == "resource-session_success_6d9a3e55.txt"
    script, marker = session.local_paths()
    assert script.name == "session-stamp.py"
    assert marker.name == session.MARKER_NAME


def test_marker_name_is_distinct():
    assert session.MARKER_NAME.startswith("resource-")
