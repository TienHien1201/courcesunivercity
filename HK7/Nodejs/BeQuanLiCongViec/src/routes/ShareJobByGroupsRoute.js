const express = require('express');
const router = express.Router();
const shareJobByGroupController = require('../controllers/ShareJobByGroupController');

router.get('/', shareJobByGroupController.getAllShareByGroups);
router.get('/:id', shareJobByGroupController.getShareJobByGroupsById)
router.post('/', shareJobByGroupController.addShareJobByGroup);
router.put('/:id', shareJobByGroupController.updateShareJobByGroup);
router.delete('/:id', shareJobByGroupController.deletShareJobByGroup);

module.exports = router;
