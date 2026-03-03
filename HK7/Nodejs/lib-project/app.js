const express = require('express');
const bodyParser = require('body-parser');
const path = require('path');
const dotenv = require('dotenv');
dotenv.config();
const app = express();
const port = 3000 || process.env.PORT;

const db = require('./src/utils/mongooseDB');
db();

const BookRoutes = require('./src/routes/book.route');
app.use('/books', BookRoutes);

app.set('view engine', 'pug');
app.set('views', './src/views');
app.use(express.static(path.join(__dirname, 'public')));
const morgan = require('morgan');
app.use(bodyParser.urlencoded({ extended: true }));
app.use(morgan('combined'));

// Middleware xử lý lỗi 404: Khi không có route nào khớp
app.use((req, res, next) => {
  console.log('404 middleware hit');
  res.status(404).render('error404');
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});
