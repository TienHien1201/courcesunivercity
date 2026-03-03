const sharejobByGroupModel = require('../models/ShareByGroupsModel');

class ShareJobByGroupsController {
  async getAllShareByGroups(req, res) {
    try {
      const shareJobByGroups = await sharejobByGroupModel.findAll();
      res.status(200).json(shareJobByGroups);
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async getShareJobByGroupsById(req, res) {
    try {
      const id = req.params.id;
      const shareJobByGroups = await sharejobByGroupModel.findbyid(id);
      res.status(200).json(shareJobByGroups);
    } catch (err) {
      res.status(404).json({ message: 'Share Job Group By NOT FOUND' });
    }
  }
  async addShareJobByGroup(req, res) {
    try {
      const shareJobByGroup = await sharejobByGroupModel.createShareJobByGroups(req.body);
      res.status(200).json({ message: 'Add Share Job by Group Success' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }

  async updateShareJobByGroup(req, res) {
    try {
      const id = req.params.id;
      const exists = await sharejobByGroupModel.findbyid(id);
      if (!exists) {
        return res.status(404).json({ message: 'Share Job by Group not found' });
      }
      const shareJobByGroup = await sharejobByGroupModel.updateShareJobByGroups(id, req.body);
      res.status(200).json({ message: 'Update Share Job by Group Success' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async deletShareJobByGroup(req, res) {
    try {
      const id = req.params.id;
      const exists = await sharejobByGroupModel.findbyid(id);
      if (!exists) {
        return res.status(404).json({ message: 'Share Job by Group not found' });
      }
      const shareJobByGroup = await sharejobByGroupModel.deleteShareJobByGroups(id);
      res.status(200).json({ message: 'Delete Share Job by Group Success' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
}
module.exports = new ShareJobByGroupsController();
