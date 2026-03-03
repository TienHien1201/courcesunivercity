const mongoose = require('mongoose');
const booksSchema = new mongoose.Schema({
  name: { type: String, required: true },
  year: { type: String, required: true },
  author: { type: String, required: true },
  createAt: { type: Date, default: Date.now },
  updateAt: { type: Date, default: Date.now },
});
module.exports = mongoose.model('books', booksSchema);
