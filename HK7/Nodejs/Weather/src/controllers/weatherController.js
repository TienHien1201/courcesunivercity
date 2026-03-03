const axios = require('axios');
const Base_Url = 'https://api.openweathermap.org/';
const API_KEY = '7b51fc25b6265aa47cd358ef69bc7509';

class WeatherController {
  async getWeather(req, res) {
    try {
      const city = req.query.city || 'Ho Chi Minh';
      const response = await axios.get(`${Base_Url}data/2.5/weather?q=${city}&appid=${API_KEY}`);

      res.status(200).json(response.data);
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }
}

module.exports = new WeatherController();
