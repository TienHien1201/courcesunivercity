const express = require('express');
const bodyParser = require('body-parser');
const cookieParser = require('cookie-parser');
const path = require('path');
const cors = require('cors');
const dotenv = require('dotenv');
dotenv.config();
const port = 3000 || process.env.PORT;
const app = express();
app.use(cors());
const morgan = require('morgan');
app.use(morgan('combined'));
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());
app.use(cookieParser());
app.set('view engine', 'pug');
app.set('views', './src/views');

app.use(express.static(path.join(__dirname, 'public')));

app.use('/users', require('./src/routes/userRoute'));
app.use('/employees', require('./src/routes/employeeRoute'));
app.get('/', (req, res) => {
  res.render('index'); //{user: {name: 'admin', email: 'hello'}});
});



// Middleware xử lý lỗi 404: Khi không có route nào khớp
app.use((req, res, next) => {
  // console.log('404 middleware hit');
  // res.status(404).render('error404');
  console.log('Time: ', Date.now());
  console.log('Request URL: ', req.originalUrl);
  console.log('Request Type: ', req.method);
  next();
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});
