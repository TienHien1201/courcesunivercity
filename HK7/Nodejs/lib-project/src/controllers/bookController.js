const bookModel = require('../models/bookModel');
class bookController {
  getAllBooks(req, res) {
    bookModel
      .find({})
      .then((book) => {
        res.status(200).send(book);
      })
      .catch((err) => {
        res.status(500).send(err);
      });
  }
  createBook(req, res) {
    const newBook = new bookModel(req.body);
    newBook
      .save()
      .then((book) => {
        res.status(201).send(book);
      })
      .catch((err) => {
        res.status(400).send(err);
      });
  }
  updateBookId = (req, res) => {
    bookModel
      .findByIdAndUpdate(req.params.id, req.body, { new: true })
      .then((book) => {
        res.status(200).send(book);
      })
      .catch((err) => {
        res.status(400).send(err);
      });
  };
  deleteBookId = (req, res) => {
    bookModel
      .findByIdAndDelete(req.params.id)
      .then((book) => {
        res.status(200).send(book);
      })
      .catch((err) => {
        res.status(400).send(err);
      });
  };
}

module.exports = new bookController();
