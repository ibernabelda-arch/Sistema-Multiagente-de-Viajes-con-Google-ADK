from travel_assistant.tools.risk_tools import assess_basic_travel_risks


def test_assess_basic_travel_risks_for_cusco():
    result = assess_basic_travel_risks("Cusco", "temporada alta")
    assert result["status"] == "success"