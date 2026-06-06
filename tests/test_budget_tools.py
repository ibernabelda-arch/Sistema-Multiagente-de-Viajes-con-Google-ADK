from travel_assistant.tools.budget_tools import estimate_trip_budget


def test_estimate_trip_budget_success():
    result = estimate_trip_budget("Cusco", 5, 80)
    assert result["status"] == "success"


def test_estimate_trip_budget_invalid_days():
    result = estimate_trip_budget("Cusco", 0, 80)
    assert result["status"] == "error"