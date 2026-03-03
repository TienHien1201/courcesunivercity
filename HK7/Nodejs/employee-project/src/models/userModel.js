const pool = require('../utils/connectDB');

const getAll = async () => {
  const row = await pool.query('SELECT * FROM user');
  return row;
};
const create = async (newUser) => {
  const { username, password, email } = newUser;
  const sql = `
        INSERT INTO USER (USERNAME, PASSWORD, EMAIL)
        VALUES (?, ?, ?)
        `;
  await pool.execute(sql, [username, password, email]);
};
const checkUser = async (username) => {
  const query = 'SELECT * FROM user WHERE USERNAME = ?';
  const row = await pool.query(query, [username]);
  return row.length;
};
const getUser = async (username) => {
  const sql = 'SELECT * FROM user WHERE USERNAME = ?';
  const [rows, fields] = await pool.execute(sql, [username]);
  return rows;
};
module.exports = {
  getAll,
  create,
  checkUser,
  getUser,
};
