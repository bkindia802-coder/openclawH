from app import process_topic

def test_process_topic():
    assert process_topic("AI") == "Processing: AI"
    assert process_topic("Machine Learning") == "Processing: Machine Learning"
    assert process_topic("") == "Processing: "
