from app.config import settings
from app.graph.state import AgentState

def test_security_config_and_state():
    assert hasattr(settings, "API_KEY")
    state_keys = AgentState.__annotations__
    assert "is_safe" in state_keys
    assert "is_grounded" in state_keys
