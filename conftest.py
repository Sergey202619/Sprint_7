
import pytest
from api_methods import ApiMethods

@pytest.fixture
def api():
    return ApiMethods()