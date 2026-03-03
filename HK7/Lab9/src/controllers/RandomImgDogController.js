const axios = require('axios');
const Base_Url = 'https://dog.ceo/api/breeds/image/random';

class RandomImgDogController {
  async index(req, res) {
    try {
      const response = await axios.get(Base_Url);
      const image = response.data.message;
       res.status(200).json(response.data);
    } catch (error) {
      res.status(500).json({ error: 'Error' });
    }
  }
}

module.exports = new RandomImgDogController();