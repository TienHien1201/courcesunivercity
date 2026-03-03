const dotenv = require('dotenv');
dotenv.config();
const { Telegraf } = require('telegraf');
const express = require('express');
const bodyParser = require('body-parser');
const cookieParser = require('cookie-parser');
const path = require('path');
const cors = require('cors');
const morgan = require('morgan');

const userRoute = require('./src/routes/userRoute');
const weatherRoute = require('./src/routes/weatherRoutes');
const RandomImgDogRoute = require('./src/routes/RandomImgDogRoute');
const ConvertLichtRoute = require('./src/routes/ConvertLichRoute');

const gemini = require('./src/utils/gemini');

const bot = new Telegraf(process.env.TELEGRAM_BOT_TOKEN || '');
const channel = process.env.TELEGRAM_CHANNEL_ID || '';

function sendMessage(message) {
  bot.telegram
    .sendMessage(channel, message)
    .then(() => console.log('Message sent to channel'))
    .catch((err) => console.error('Error sending message:', err));
}
bot.on('text', async (ctx) => {
  const userMessage = ctx.message.text;
  console.log('Received message:', userMessage);

  try {
    // Gọi Gemini để tạo phản hồi
    const geminiResponse = await gemini.generateText(userMessage);
    ctx.reply(geminiResponse);
    sendMessage(
      `Tin nhắn từ ${
        ctx.from.username || ctx.from.id
      }: ${userMessage}\nGemini trả lời: ${geminiResponse}`
    );
  } catch (error) {
    console.error('Error with Gemini:', error);
    ctx.reply('Có lỗi xảy ra, vui lòng thử lại!');
  }
});


// Khởi động bot
bot
  .launch()
  .then(() => console.log('Telegram Bot is running'))
  .catch((err) => console.error('Error launching bot:', err));

// Khởi tạo Express
const app = express();
const port = process.env.PORT || 3001;

app.use(cors());
app.use(morgan('combined'));
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());
app.use(cookieParser());
app.use(express.static(path.join(__dirname, 'public')));
app.set('view engine', 'pug');
app.set('views', './src/views');

// Routes
app.use('/api', userRoute);
app.use('/api', weatherRoute);
app.use('/api', RandomImgDogRoute);
app.use('/api', ConvertLichtRoute);

app.get('/', (req, res) => {
  res.render('index');
});

// Middleware xử lý lỗi 404
app.use((req, res, next) => {
  console.log('Time:', Date.now());
  console.log('Request URL:', req.originalUrl);
  console.log('Request Type:', req.method);
  res.status(404).send('Not Found');
});

// Khởi động server
app.listen(port, () => {
  console.log(`App listening at http://localhost:${port}`);
});

// Xử lý khi server hoặc bot dừng
process.once('SIGINT', () => {
  bot.stop('SIGINT');
  process.exit(0);
});
process.once('SIGTERM', () => {
  bot.stop('SIGTERM');
  process.exit(0);
});
