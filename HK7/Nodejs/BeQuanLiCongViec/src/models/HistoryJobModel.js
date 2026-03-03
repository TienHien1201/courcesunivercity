const pool = require('../utils/connectDB');

const getAllHistoryJob = async () => {
  const query = 'SELECT * FROM lichsucongviec';
  const row = await pool.query(query);
  return row;
};
const createHistoryJob = async (newHistoryJob) => {
  const { ID, MaCongViec, TenCongViec, TrangThai } = newHistoryJob;
  const query =
    'INSERT INTO lichsucongviec(Id, MaCongViec, TenCongViec, TrangThai) VALUES(?,?,?,?)';
  const result = await pool.query(query, [ID, MaCongViec, TenCongViec, TrangThai]);
  return result;
};

const findHistoryJobByID = async (id) => {
  const query = 'SELECT * FROM lichsucongviec WHERE ID = ?';
  const row = await pool.query(query, [id]);
  return row;
};

const updateJobHistory = async (id, newHistoryJob) => {
  const { MaCongViec, TenCongViec, TrangThai } = newHistoryJob;
  const query =
    'UPDATE lichsucongviec SET MaCongViec = ?, TenCongViec = ?, TrangThai = ? WHERE Id = ?';
  const [result] = await pool.query(query, [MaCongViec, TenCongViec, TrangThai, id]);
  const [row] = await pool.query('select * from lichsucongviec where Id = ?', [id]);
  return row[0];
};

const deleteHistoryJob = async (id) => {
  const query = 'DELETE from lichsucongviec where Id = ?';
  const [result] = await pool.query(query, [id]);
  return result;
};

module.exports = {
  getAllHistoryJob,
  createHistoryJob,
  updateJobHistory,
  findHistoryJobByID,
  deleteHistoryJob,
};
