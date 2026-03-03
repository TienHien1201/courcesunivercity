const axios = require('axios');
const Base_Url = 'https://open.oapi.vn/date/convert-to-lunar';

class ConvertLichController {
  async convertToLunar(req, res) {
    try {
      const date = req.params.date;
      const response = await axios.get(`${Base_Url}+${date}`);
      res.status(200).json(response.data);
    } catch (error) {
      res.status(500).json({ message: error });
    }
  }
}
module.exports = new ConvertLichController();
