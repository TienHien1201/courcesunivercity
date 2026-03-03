const express = require('express');
const app = express();
const path = require('path');
const { title } = require('process');
// // Danh sách người dùng mẫu
// const users = [
//   { id: 1, name: 'Alice', email: 'alice@example.com' },
//   { id: 2, name: 'Bob', email: 'bob@example.com' },
//   { id: 3, name: 'Charlie', email: 'charlie@example.com' },
// ];

app.use('/static', express.static('public'));
app.set('view engine', 'pug');
app.set('view', './view');
// Endpoint cho trang chủ
app.get('/', (req, res) => {
  res.send('<h1>HELLO WORLD!</h1>');
  res.render('index', { title: 'Heyy', message: 'Hello there' });
});

// Endpoint cho trang đăng nhập

// // Endpoint để lấy danh sách người dùng
// app.get('/getUsers', (req, res) => {
//   res.json(users); // Trả về dữ liệu người dùng dưới dạng JSON
// });

// Khởi chạy server
app.listen(3000, () => {
  console.log('Server is running on http://localhost:3000');
});
