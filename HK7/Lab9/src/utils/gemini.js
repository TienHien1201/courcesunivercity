const { GoogleGenerativeAI } = require('@google/generative-ai');
const dotenv = require('dotenv');
dotenv.config();
const genAI = new GoogleGenerativeAI(process.env.GOOGLE_API_KEY);
const model = genAI.getGenerativeModel({ model: 'gemini-1.5-flash' });
async function generateText(prompt) {
  try {
    const resaut = await model.generateContent(prompt);
    console.log(resaut.response.text());
    return resaut.response.text();
  } catch (error) {
    console.log(error);
    return 'Error generating text';
  }
}
module.exports = {
  generateText,
};
