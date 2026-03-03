const shareJobModel = require('../models/ShareJobModel');

class ShareJobController {
  async getAllShareJobs(req, res) {
    try {
      const shareJobs = await shareJobModel.findAllShareJobs();
      res.status(200).json(shareJobs);
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async getShareJobsById(req, res) {
    try {
      const id = req.params.id;
      const shareJobs = await shareJobModel.findAllShareJobs(id);
      res.status(200).json(shareJobs);
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async addShareJob(req, res) {
    try {
      const shareJob = await shareJobModel.createShareJob(req.body);
      res.status(200).json({ message: 'Added share job successfully' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }

  async updateShareJob(req, res) {
    try {
      const id = req.params.id;
      const exists = await shareJobModel.findShareJobsById(id);
      if (!exists) {
        return res.status(404).json({ message: 'Share Job not found' });
      }
      const shareJob = await shareJobModel.UpdateShareJob(id, req.body);
      res.status(200).json({ message: 'Share Job successfully updated' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
  async deleteShareJob(req, res) {
    try {
      const id = req.params.id;
      const exists = await shareJobModel.findShareJobsById(id);
      if (!exists) {
        return res.status(404).json({ message: 'Share Job not found' });
      }
      const shareJob = await shareJobModel.deleteShareJob(id);
      res.status(200).json({ message: 'Share Job deleted successfully' });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
}

module.exports = new ShareJobController();
