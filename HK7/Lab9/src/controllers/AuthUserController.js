const User = require('../models/userModel');
const auth = require('../utils/auth');
const bcrypt = require('bcrypt');

class UserController {
  async getAllUsers(req, res) {
    try {
      const users = await User.getAll();
      res.status(201).json(users);
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }

  async getUserById(req, res) {
    try {
      const { id } = req.params;
      const user = await User.getById(id);
      res.status(200).json(user);
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }
  async createUser(req, res) {
    try {
      const newUser = req.body;
      const user = await User.getUser(newUser.username);
      if (user.length > 0) {
        return res.status(400).json('User already exists');
      }
      newUser.password = await bcrypt.hash(newUser.password, 10);
      await User.create(newUser);
      res.status(201).json('User created successfully');
    } catch (error) {
      console.log(error);
      res.status(500).json(error);
    }
  }
  async login(req, res) {
    const { username, password } = req.body;
    const user = await User.getUser(username);
    if (user.length === 0) {
      return res.redirect('/users/login');
    }
    const isMatch = await bcrypt.compare(password, user[0].PASSWORD);
    if (!isMatch) {
      return res.redirect('/users/login');
    }

    // Dang nhap thanh cong
    const accessToken = auth.generateAccessToken({ username });
    res.cookie('access_token', accessToken, { httpOnly: true });
    return res.redirect('/');
    // return res.status(200).json(accessToken);
  }

  async updateUser(req, res) {
    try {
      const { id } = req.params;
      const { username, password } = req.body;
      const hashedPassword = await bcrypt.hash(password, 10);
      const user = { username, password: hashedPassword };
      const result = await User.update(id, user);
      res.status(200).json(result);
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }

  async deleteUser(req, res) {
    try {
      const { id } = req.params;
      const result = await User.delete(id);
      res.status(200).json(result);
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }
  async logOut(req, res) {
    res.clearCookie('accessToken');
    res.redirect('/users/login');
  }
}
module.exports = new UserController();
