from src.planner import make_plan


def test_plan_has_contracts():
    p = make_plan("Create a market report on EVs")
    assert "retrieve" in p.contracts
    assert "calculator" in p.contracts
    assert "write_file" in p.contracts
