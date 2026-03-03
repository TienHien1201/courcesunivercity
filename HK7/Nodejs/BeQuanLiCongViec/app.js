const express = require('express');
const bodyParser = require('body-parser');
const cookieParser = require('cookie-parser');
const path = require('path');
const cors = require('cors');
const dotenv = require('dotenv');
const jobRoute = require('./src/routes/JobRoute');
const userRoute = require('./src/routes/userRoute');
const employeeRoute = require('./src/routes/employeeRoute');
const historyJobRoute = require('./src/routes/HistoryJobRoute');
const shareJobsRoute = require('./src/routes/ShareJobsRoute');
const shareByGroupsRoute = require('./src/routes/ShareJobByGroupsRoute');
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

app.use('/users', userRoute);
app.use('/employees', employeeRoute);
app.use('/jobs', jobRoute);
app.use('/history', historyJobRoute);
app.use('/sharejob', shareJobsRoute);
app.use('/sharejobbygroup', shareByGroupsRoute);
app.get('/', (req, res) => {
  res.render('index');
});

// Middleware xử lý lỗi 404: Khi không có route nào khớp
app.use((req, res, next) => {
  console.log('Time: ', Date.now());
  console.log('Request URL: ', req.originalUrl);
  console.log('Request Type: ', req.method);
  next();
});

app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});
