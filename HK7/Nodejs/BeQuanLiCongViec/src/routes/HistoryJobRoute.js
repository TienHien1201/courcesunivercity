const express = require('express');
const router = express.Router();
const historyController = require('../controllers/HistoryJobController');

router.get('/', historyController.AllHistoryjobs);
router.get('/:id', historyController.getHistoryById);
router.post('/', historyController.addHistoryJob);
router.put('/:id', historyController.updateHistoryJob);
router.delete('/:id', historyController.deleteHistoryJob);

module.exports = router;
