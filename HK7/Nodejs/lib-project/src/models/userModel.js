const mongoose = require('mongoose');
const userShema = new mongoose.Schema({
  username: { String, required: true },
  password: { String, required: true },
});
