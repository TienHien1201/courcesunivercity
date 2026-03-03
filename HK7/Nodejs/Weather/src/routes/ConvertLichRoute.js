const express = require('express');
const route = express.Router();
const ConvertLichController = require('../controllers/ConvertLichController');

route.get('/licham', ConvertLichController.convertToLunar);
module.exports = route;