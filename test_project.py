from project import get_priority


def test_high_priority_by_age():
    result = get_priority("Vicky", 65, "no")
    assert "Priority: HIGH" in result


def test_high_priority_by_urgency():
    result = get_priority("Anu", 30, "yes")
    assert "Priority: HIGH" in result


def test_normal_priority():
    result = get_priority("Ravi", 25, "no")
    assert "Priority: NORMAL" in result
