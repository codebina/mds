import io
import json
import sys
import unittest
from unittest.mock import MagicMock, patch

import meteo

CURRENT_RESPONSE = {
    "current_condition": [
        {
            "temp_C": "22",
            "humidity": "65",
            "weatherDesc": [{"value": "Ploaie"}],
        }
    ],
    "request": [{"query": "Lat 44.43 and Lon 26.10"}],
}

FORECAST_RESPONSE = {
    "request": [{"query": "Lat 48.86 and Lon 2.35"}],
    "weather": [
        {
            "date": "2026-06-19",
            "avgtempC": "25",
            "hourly": [{"weatherDesc": [{"value": "Soare"}]}],
        },
        {
            "date": "2026-06-20",
            "avgtempC": "22",
            "hourly": [{"weatherDesc": [{"value": "Noros"}]}],
        },
        {
            "date": "2026-06-21",
            "avgtempC": "20",
            "hourly": [{"weatherDesc": [{"value": "Ploaie"}]}],
        },
    ],
}


def mock_response(data: dict, status_code: int = 200) -> MagicMock:
    resp = MagicMock()
    resp.status_code = status_code
    resp.json.return_value = data
    resp.text = json.dumps(data) if status_code == 200 else "location not found"
    return resp


class TestGetWeather(unittest.TestCase):
    @patch("meteo.requests.get")
    def test_get_weather_success(self, mock_get):
        mock_get.return_value = mock_response(CURRENT_RESPONSE)
        result = meteo.get_weather("Bucuresti")
        self.assertEqual(result["current_condition"][0]["temp_C"], "22")

    @patch("meteo.requests.get")
    def test_get_weather_city_not_found(self, mock_get):
        mock_get.return_value = mock_response({"error": "not found"}, status_code=500)
        with self.assertRaises(SystemExit):
            meteo.get_weather("InvalidCity")

    @patch("meteo.requests.get")
    def test_get_weather_connection_error(self, mock_get):
        mock_get.side_effect = meteo.requests.exceptions.ConnectionError()
        with self.assertRaises(SystemExit):
            meteo.get_weather("Bucuresti")

    @patch("meteo.requests.get")
    def test_get_weather_timeout(self, mock_get):
        mock_get.side_effect = meteo.requests.exceptions.Timeout()
        with self.assertRaises(SystemExit):
            meteo.get_weather("Bucuresti")


class TestDisplayCurrentWeather(unittest.TestCase):
    def test_display_current_weather(self):
        output = io.StringIO()
        with patch("sys.stdout", output):
            meteo.display_current_weather("Bucuresti", CURRENT_RESPONSE)
        text = output.getvalue()
        self.assertIn("Vremea in Bucuresti", text)
        self.assertIn("Temperatura: 22", text)
        self.assertIn("Stare: Ploaie", text)
        self.assertIn("Umiditate: 65", text)


class TestDisplayForecast(unittest.TestCase):
    def test_display_forecast(self):
        output = io.StringIO()
        with patch("sys.stdout", output):
            meteo.display_forecast("Paris", FORECAST_RESPONSE)
        text = output.getvalue()
        self.assertIn("Prognoza pentru Paris", text)
        self.assertIn("2026-06-19", text)
        self.assertIn("2026-06-20", text)
        self.assertIn("2026-06-21", text)
        self.assertIn("25", text)
        self.assertIn("22", text)
        self.assertIn("20", text)


class TestMainFunction(unittest.TestCase):
    @patch("meteo.sys.stdout", new_callable=io.StringIO)
    @patch("meteo.requests.get")
    def test_main_current_weather(self, mock_get, mock_stdout):
        mock_get.return_value = mock_response(CURRENT_RESPONSE)
        with patch("sys.argv", ["meteo.py", "Bucuresti"]):
            meteo.main()
        text = mock_stdout.getvalue()
        self.assertIn("Vremea in Bucuresti", text)
        self.assertIn("Temperatura: 22", text)

    @patch("meteo.sys.stdout", new_callable=io.StringIO)
    @patch("meteo.requests.get")
    def test_main_forecast(self, mock_get, mock_stdout):
        mock_get.return_value = mock_response(FORECAST_RESPONSE)
        with patch("sys.argv", ["meteo.py", "--prognoza", "Paris"]):
            meteo.main()
        text = mock_stdout.getvalue()
        self.assertIn("Prognoza pentru Paris", text)
        self.assertIn("2026-06-19", text)

    @patch("meteo.requests.get")
    def test_main_city_not_found(self, mock_get):
        mock_get.return_value = mock_response({"error": "not found"}, status_code=500)
        with patch("sys.argv", ["meteo.py", "InvalidCity"]):
            with self.assertRaises(SystemExit):
                meteo.main()

    @patch("meteo.requests.get")
    def test_main_no_args(self, mock_get):
        with patch("sys.argv", ["meteo.py"]):
            with self.assertRaises(SystemExit):
                meteo.main()


if __name__ == "__main__":
    unittest.main()
