const { json } = require('body-parser');
const jobModel = require('../models/JobModel');

class JobController {
  async getAll(req, res) {
    try {
      const jobs = await jobModel.getAllJob();
      res.status(200).json(jobs);
    } catch (err) {
      res.status(500).json({ message: 'Error fetching jobs' });
    }
  }
  async getJobbyId(req, res) {
    try {
      const jobId = req.params.id;
      const job = await jobModel.findJobByID(jobId);
      res.status(200).json(job);
    } catch (err) {
      res.status(404).json({ message: 'Job not found' });
    }
  }
  async addJob(req, res) {
    try {
      const job = await jobModel.createjob(req.body);
      res.status(200).json(job);
    } catch (err) {
      res.status(500).json({ message: err });
    }
  }
  async UpdateJob(req, res) {
    try {
      const id = req.params.id; 
      const exists = await jobModel.findJobByID(id);
      if (!exists) {
        return res.status(404).json({ message: 'Job not found' });
      }
      const job = await jobModel.updateJob(id, req.body);
      return res.status(200).json({ message: 'Update employee success', job });
      mới;
    } catch (err) {
      return res.status(500).json({ message: err.message });
    }
  }

  async Delete(req, res) {
    try {
      const id = req.params.id;
      const exists = await jobModel.findJobByID(id);
      if (!exists) {
        res.status(404).json({ message: 'Job not found' });
      }
      const job = await jobModel.deleteJob(id);
      res.status(200).json({ message: 'Job deleted successfully', job });
    } catch (err) {
      res.status(500).json({ message: err.message });
    }
  }
}
module.exports = new JobController();
