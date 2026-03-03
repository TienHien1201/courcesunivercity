const express = require('express');
const router = express.Router();
const shareJobsController = require('../controllers/ShareJobController');

router.get('/', shareJobsController.getAllShareJobs);
router.get('/:id', shareJobsController.getShareJobsById);
router.post('/', shareJobsController.addShareJob);
router.put('/:id', shareJobsController.updateShareJob);
router.delete('/:id', shareJobsController.deleteShareJob);

module.exports = router;
