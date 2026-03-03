const express = require('express');
const route = express.Router();
const RandomImgDogController = require('../controllers/RandomImgDogController')

route.get('/dog', RandomImgDogController.index);

module.exports = route;
