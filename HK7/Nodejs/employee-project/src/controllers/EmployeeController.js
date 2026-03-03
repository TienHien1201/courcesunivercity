const Employee = require('../models/employeeModel');

class EmployeeController {
  async getAllEmployees(req, res) {
    try {
      const employees = await Employee.getAll();
      res.status(200).json(employees); // Sửa lại mã trạng thái thành 200 OK
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }

  async createEmployee(req, res) {
    try {
      const employee = await Employee.createEmployee(req.body);
      res.status(201).json({ message: 'Create employee success' });
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }

  async updateEmployee(req, res) {
    try {
      const { id } = req.params;
      const exists = await Employee.findId(id);

      if (!exists) {
        return res.status(404).json({ message: 'Employee not found' });
      }

      const result = await Employee.updateEmployee(id, req.body);
      res.status(200).json({ message: 'Update employee success', result });
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }

  async deleteEmployee(req, res) {
    try {
      const { id } = req.params;
      const exists = await Employee.findId(id);

      if (!exists) {
        return res.status(404).json({ message: 'Employee not found' });
      }

      const result = await Employee.deleteEmployee(id);
      res.status(200).json({ message: 'Delete employee success', result });
    } catch (error) {
      res.status(500).json({ message: error.message });
    }
  }
}

module.exports = new EmployeeController();
