const { default: mongoose } = require('mongoose');
const connect = async () => {
  try {
    await mongoose.connect(process.env.MONGO_URL);
    console.log('Mongoose connection succeeded');
  } catch (err) {
    console.log('Mongoose connection failed');
    process.exit(1);
  }
};

module.exports = connect;
