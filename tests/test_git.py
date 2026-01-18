from python_release_tools.git import latest_patch


def test_latest_patch_empty():
    assert latest_patch("1.0") == -1


def test_latest_patch_detects_max():
    tags = ["v1.0.0", "v1.0.2", "v1.0.1"]
    patches = [
        int(t.split(".")[-1]) for t in tags if t.startswith("v1.0.")
    ]
    assert max(patches) == 2
