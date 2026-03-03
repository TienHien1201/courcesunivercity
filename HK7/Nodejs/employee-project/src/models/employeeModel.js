const pool = require('../utils/connectDB');

const getAll = async () => {
  const row = await pool.query('SELECT * FROM employee');
  return row;
};

const createEmployee = async (newEmployee) => {
  const { EMP_ID, EMP_NAME, EMP_NO, HIRE_DATE, JOB, SALARY, DEPT_ID, MNG_ID } = newEmployee;
  const query =
    'INSERT INTO employee (EMP_ID, EMP_NAME, EMP_NO, HIRE_DATE, JOB, SALARY, DEPT_ID, MNG_ID) VALUES (?, ?, ?, ?, ?, ?, ?, ?)';
  const row = await pool.query(query, [
    EMP_ID,
    EMP_NAME,
    EMP_NO,
    HIRE_DATE,
    JOB,
    SALARY,
    DEPT_ID,
    MNG_ID,
  ]);
  return row;
};

const findId = async (EMP_ID) => {
  const query = 'SELECT * FROM employee WHERE EMP_ID = ?';
  const [rows] = await pool.query(query, [EMP_ID]);
  return rows.length > 0; // Trả về true nếu có EMP_ID, false nếu không
};

const updateEmployee = async (EMP_ID, employee) => {
  const query = 'UPDATE employee SET ? WHERE EMP_ID = ?';
  const [result] = await pool.query(query, [employee, EMP_ID]);
  return result;
};

const deleteEmployee = async (EMP_ID) => {
  const query = 'DELETE FROM employee WHERE EMP_ID = ?';
  const [result] = await pool.query(query, [EMP_ID]);
  return result;
};
module.exports = { getAll, createEmployee, findId, updateEmployee, deleteEmployee };
