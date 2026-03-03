const express = require('express');
const bodyParser = require('body-parser');
const app = express();
const multer = require('multer');

app.use('/static', express.static('public'));
app.use(bodyParser.urlencoded({ extended: false }));
app.set('view engine', 'pug');
app.set('views', './views');

const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    cb(null, 'uploads');
  },
  filename: (req, file, cb) => {
    cb(null, file.originalname);
  },
});

// Endpoint cho trang chủ
app.get('/', (req, res) => {
  res.send('<h1>HELLO WORLD!</h1>');
  res.render('index', { title: 'Heyy', message: 'Hello there' });
});

app.get('/getuser', (req, res) => {
  console.log(req.query);
  const id = req.query.id;
  console.log(req.query);
  //handle logic
  // res.send('Get user: ' + id);

  res.status(200).json({
    id: id,
    name: 'Nguyen Van A',
    age: 20,
  });
});

//Khoi tao multer voi cau hinh storage
const upload = multer({ storage: storage });

// Endpoint để
app.get('/login', (req, res) => {
  res.render('login');
});
app.get('/register', (req, res) => {
  res.render('register');
});

app.get('/upload', (req, res) => {
  res.render('upload');
});
app.get('/info', (req, res) => {
  res.render('info');
});

// Route xử lý upload
app.post('/upload', upload.single('file'), (req, res) => {
  const { username, password } = req.body;
  const file = req.file;
  res.send(` 
<h1>Upload Success!</h1> 
<p>Username: ${username}</p> 
<p>Password: ${password}</p> 
<p>Uploaded File: ${file.originalname}</p> 
<p>Saved at: ${file.path}</p> 
`);
});

// Khởi chạy server
app.listen(3000, () => {
  console.log('Server is running on http://localhost:3000');
});
