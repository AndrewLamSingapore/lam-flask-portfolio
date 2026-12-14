from scripts.sqlite_crash_consistency import exercise


def test_crash_atomicity_and_committed_recovery():
    result = exercise()
    assert result["synthetic_only"]
    assert result["all_passed"]
    cases = {row["stage"]: row for row in result["cases"]}
    assert set(cases) == {"partial", "before_commit", "after_commit"}
    for stage in ("partial", "before_commit"):
        assert cases[stage]["messages"] == cases[stage]["receipts"] == [1]
    assert cases["after_commit"]["messages"] == cases["after_commit"]["receipts"] == [1, 2]
    assert all(row["integrity"] for row in cases.values())
