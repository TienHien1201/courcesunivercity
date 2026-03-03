const pool = require('../utils/connectDB');

const findAllShareJobs = async () => {
  const query = 'SELECT * FROM PhanCongCongViec';
  const row = await pool.query(query);
  return row;
};

const findShareJobsById = async (id) => {
  const query = 'SELECT * FROM PhanCongCongViec WHERE Id = ?';
  const row = await pool.query(query, [id]);
  return row;
};

const createShareJob = async (newShareJob) => {
  const { Id, MaCongViec, MaNguoiDung, VaiTro, NgayPhanCong } = newShareJob;
  const query =
    'insert into PhanCongCongViec(Id, MaCongViec, MaNguoiDung, VaiTro, NgayPhanCong) VALUES(?, ?, ?, ?, ?)';
  const row = await pool.query(query, [Id, MaCongViec, MaNguoiDung, VaiTro, NgayPhanCong]);
  return row;
};

const UpdateShareJob = async (id, shareJob) => {
  const { MaCongViec, MaNguoiDung, VaiTro, NgayPhanCong } = shareJob;
  const query =
    'UPDATE PhanCongCongViec SET MaCongViec = ?, MaNguoiDung = ?, VaiTro = ?, NgayPhanCong = ? WHERE Id = ?';
  const row = await pool.query(query, [MaCongViec, MaNguoiDung, VaiTro, NgayPhanCong, id]);
  const [result] = await pool.query('Select * from PhanCongCongViec where Id = ?', [id]);
  return result[0];
};

const deleteShareJob = async (id) => {
  const query = 'DELETE FROM PhanCongCongViec WHERE Id = ?';
  const row = await pool.query(query, [id]);
  return row;
};
module.exports = {
  findAllShareJobs,
  findShareJobsById,
  createShareJob,
  UpdateShareJob,
  deleteShareJob,
};
