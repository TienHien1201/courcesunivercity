const pool = require('../utils/connectDB');

const findAll = async () => {
  const query = 'SELECT * FROM PhanTheoBan';
  const result = await pool.query(query);
  return result;
};

const findbyid = async (id) => {
  const query = 'SELECT * FROM PhanTheoBan WHERE id = ?';
  const result = await pool.query(query, [id]);
  return result;
};

const createShareJobByGroups = async (newShareByGroup) => {
  const { Id, TenBan, MoTa } = newShareByGroup;
  const query = 'INSERT INTO PhanTheoBan(Id, TenBan, MoTa) VALUES(?, ?, ?)';
  const result = await pool.query(query, [Id, TenBan, MoTa]);
  return result;
};

const updateShareJobByGroups = async (id, sharejobByGroup) => {
  const { TenBan, MoTa } = sharejobByGroup;
  const query = 'UPDATE PhanTheoBan SET TenBan = ?, MoTa = ? WHERE Id = ?';
  const result = await pool.query(query, [TenBan, MoTa, id]);
  const [row] = await pool.query('SELECT * FROM PhanTheoBan');
  return row[0];
};

const deleteShareJobByGroups = async (id) => {
  const query = 'DELETE FROM PhanTheoBan WHERE id = ?';
  const result = await pool.query(query, [id]);
  return result;
};

module.exports = {
  findAll,
  findbyid,
  createShareJobByGroups,
  updateShareJobByGroups,
  deleteShareJobByGroups,
};
