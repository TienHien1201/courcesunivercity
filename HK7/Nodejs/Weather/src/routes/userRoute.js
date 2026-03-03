const express = require('express');
const router = express.Router();
const userController = require('../controllers/AuthUserController');

router.get('/', userController.getAllUsers);
router.get('/:id', userController.getUserById);
router.post('/', userController.createUser);
router.post('/login', userController.login);
router.put('/:id', userController.updateUser);
router.delete('/:id', userController.deleteUser);
router.get('/login', (req,res)=> res.render('login'));
router.get('/logout', userController.logOut);


module.exports = router;
