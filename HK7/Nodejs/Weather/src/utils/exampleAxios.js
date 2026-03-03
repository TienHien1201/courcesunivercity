const axios = require('axios');
const baseUrl = 'https://jsonplaceholder.typicode.com/posts';

const getPost = async () => {
  try {
    const response = await axios.get(baseUrl);
    console.log(response.data);
    return response.data;
  } catch (error) {
    console.error(error);
  }
};
const getPostDetail = async (id) => {
  try {
    const response = await axios.get(`${baseUrl}/${id}`);
    console.log(response.data);
    return response.data;
  } catch (error) {
    console.error(error);
  }
};

const createPost = async (newPost) => {
  try {
    const response = await axios.post(baseUrl, newPost);
    console.log(response);
    return response.data;
  } catch (error) {
    console.error(error);
  }
};

module.exports = {
  getPost,
  getPostDetail,
};
