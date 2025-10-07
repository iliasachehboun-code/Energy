# Tools/energy_api_tools.py
import requests

class EnergyAPITools:
    """Handles connection with external energy APIs."""
    def fetch_sensor_data(self, url: str):
        response = requests.get(url)
        return response.json()
