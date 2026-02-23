"""
Integration tests for Flask routes.
"""

import pytest
import json
from app import create_app

@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    """Test the /health endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data == {"status": "healthy"}

def test_index(client):
    """Test the root endpoint returns HTML."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'AD-HTC Fuel-Enhanced Gas Cycle Analyzer' in response.data

def test_analyze_valid(client):
    """Test /analyze with valid input data."""
    payload = {
        'homogenizer': {'moisture': 80, 'flow': 1000},
        'ad': {'temperature': 35, 'retention_time': 20},
        'htc': {'temperature': 220, 'pressure': 25},
        'compressor': {'pressure_ratio': 10, 'efficiency': 85},
        'turbine': {'efficiency': 90}
    }
    response = client.post('/analyze',
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] is True
    assert 'hs_diagram' in data
    assert 'th_diagram' in data
    assert 'state_properties' in data
    assert len(data['state_properties']) > 0

def test_analyze_invalid_moisture(client):
    """Test /analyze with invalid moisture (out of range)."""
    payload = {
        'homogenizer': {'moisture': 150, 'flow': 1000},
        'ad': {'temperature': 35, 'retention_time': 20},
        'htc': {'temperature': 220, 'pressure': 25},
        'compressor': {'pressure_ratio': 10, 'efficiency': 85},
        'turbine': {'efficiency': 90}
    }
    response = client.post('/analyze',
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data
    assert 'details' in data
    assert any('moisture' in err.lower() for err in data['details'])

def test_analyze_missing_data(client):
    """Test /analyze with missing data."""
    response = client.post('/analyze',
                           data=json.dumps({}),
                           content_type='application/json')
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data

def test_analyze_no_json(client):
    """Test /analyze with no JSON payload."""
    response = client.post('/analyze')
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data