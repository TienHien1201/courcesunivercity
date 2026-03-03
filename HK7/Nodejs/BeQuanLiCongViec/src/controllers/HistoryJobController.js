const HistoryJobModel = require('../models/HistoryJobModel');

class HistoryController {
  async AllHistoryjobs(req, res) {
    try {
      const historyjobs = await HistoryJobModel.getAllHistoryJob();
      res.status(200).json(historyjobs);
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async getHistoryById(req, res) {
    try {
      const id = req.params.id;
      const historyjob = await HistoryJobModel.findHistoryJobByID(id);
      res.status(200).json(historyjob);
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async addHistoryJob(req, res) {
    try {
      const historyjob = await HistoryJobModel.createHistoryJob(req.body);
      res.status(200).json({ message: 'Add history job successfully' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async updateHistoryJob(req, res) {
    try {
      const id = req.params.id;
      const exists = await HistoryJobModel.findHistoryJobByID(id);
      if (!exists) {
        return res.status(404).json({ message: 'History job not found' });
      }
      const historyjob = await HistoryJobModel.updateJobHistory(id, req.body);
      res.status(200).json({ message: 'Update history job successfully' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }

  async deleteHistoryJob(req, res) {
    try {
      const id = req.params.id;
      const exists = await HistoryJobModel.findHistoryJobByID(id);
      if (!exists) {
        return res.status(404).json({ message: 'History job not found' });
      }
      const historyjob = await HistoryJobModel.deleteHistoryJob(id);
      res.status(200).json({ message: 'Delete history job successfully' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
}

module.exports = new HistoryController();
