import pytest
from unittest.mock import patch, MagicMock
from services.robot_parser import RobotTxtParser

@patch('urllib.robotparser.RobotFileParser')
def test_is_allowed(mock_robot):
    # Setup mock
    mock_instance = MagicMock()
    mock_instance.can_fetch.return_value = True
    mock_robot.return_value = mock_instance
    
    parser = RobotTxtParser(user_agent="TestAgent")
    
    # Test allowed URL
    assert parser.is_allowed("http://example.com/page") == True
    mock_instance.set_url.assert_called_with("http://example.com/robots.txt")
    mock_instance.read.assert_called_once()
    mock_instance.can_fetch.assert_called_with("TestAgent", "http://example.com/page")

@patch('urllib.robotparser.RobotFileParser')
def test_is_not_allowed(mock_robot):
    mock_instance = MagicMock()
    mock_instance.can_fetch.return_value = False
    mock_robot.return_value = mock_instance
    
    parser = RobotTxtParser(user_agent="TestAgent")
    
    # Test blocked URL
    assert parser.is_allowed("http://example.com/private") == False
