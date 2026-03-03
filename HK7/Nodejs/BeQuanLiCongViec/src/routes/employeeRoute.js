const express = require('express');
const router = express.Router();
const auth = require('../utils/auth');
const employeeController = require('../controllers/EmployeeController');
// function middleware(req, res, next) {
//   console.log('Time: ', Date.now());
//   console.log('Request URL: ', req.originalUrl);
//   console.log('Request Type: ', req.method);
//   next();
// }
router.get('/', auth.middlewareAuth, employeeController.getAllEmployees);
router.post('/', auth.middlewareAuth, employeeController.createEmployee);
router.put('/:id', auth.middlewareAuth, employeeController.updateEmployee);
router.delete('/:id', auth.middlewareAuth, employeeController.deleteEmployee);

module.exports = router;
