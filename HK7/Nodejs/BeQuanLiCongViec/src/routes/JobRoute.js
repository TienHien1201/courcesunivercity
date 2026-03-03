const express = require('express');
const router = express.Router();
const JobController = require('../controllers/JobController');

router.get('/', JobController.getAll);
router.get('/:id', JobController.getJobbyId);
router.post('/', JobController.addJob);
router.put('/:id', JobController.UpdateJob);
router.delete('/:id', JobController.Delete);

module.exports = router;
