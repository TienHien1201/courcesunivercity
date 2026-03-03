const express = require('express');
const routes = express.Router();
const app = express();
const bookController = require('../controllers/bookController');

routes.get('/', bookController.getAllBooks);
routes.post('/', bookController.createBook);
routes.put('/:id', bookController.updateBookId);
routes.delete('/:id', bookController.deleteBookId);
module.exports = routes;
