#def test_addition():
#    assert 2 + 2 ==4
#def test_subtraction():
#    assert 5 - 2 == 2 
def test_tool_count():
    qa_tools = {"testrail":"tracks cases","selenium":"browser automation"}
    assert len(qa_tools) == 2
def test_tool_exists():
    qa_tools = {"testrail":"tracks cases","selenium":"browser automation"}
    assert "testrail" in qa_tools