const pool = require('../utils/connectDB');

const getAllJob = async () => {
  const row = await pool.query('SELECT * FROM CongViec');
  return row;
};

const createjob = async (newJob) => {
  const { Id, TenCongViec, MucDoUuTien, NgayBatDau, NgayKetThuc, TrangThai, GhiChu } = newJob;
  const query =
    'INSERT INTO CongViec (Id, TenCongViec, MucDoUuTien,NgayBatDau, NgayKetThuc, TrangThai, GhiChu) VALUES (?, ?, ?, ?, ?, ?, ?)';
  const row = await pool.query(query, [
    Id,
    TenCongViec,
    MucDoUuTien,
    NgayBatDau,
    NgayKetThuc,
    TrangThai,
    GhiChu,
  ]);
  return row;
};
const findJobByID = async (id) => {
  const query = 'Select ID from CongViec WHERE ID = ?';
  const row = await pool.query(query, id);
  return row;
};

const updateJob = async (id, job) => {
  const { TenCongViec, MucDoUuTien, NgayBatDau, NgayKetThuc, TrangThai, GhiChu } = job;
  const updateQuery =
    'UPDATE CongViec SET TenCongViec = ?, MucDoUuTien = ?, NgayBatDau = ?, NgayKetThuc = ?, TrangThai = ?, GhiChu = ? WHERE Id = ?';
  const [result] = await pool.query(updateQuery, [
    TenCongViec,
    MucDoUuTien,
    NgayBatDau,
    NgayKetThuc,
    TrangThai,
    GhiChu,
    id,
  ]);

  const [updatedRow] = await pool.query('SELECT * FROM CongViec WHERE Id = ?', [id]);
  return updatedRow[0];
};

const deleteJob = async (id) => {
  const query = 'DELETE FROM CongViec WHERE ID = ? ';
  const result = await pool.query(query, [id]);
  return result;
};

module.exports = { getAllJob, createjob, updateJob, deleteJob, findJobByID };
