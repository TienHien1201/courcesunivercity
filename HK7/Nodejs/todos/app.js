// Import required modules
const express = require('express');
const bodyParser = require('body-parser');

// Initialize the app and middleware
const app = express();
app.use(bodyParser.json());

// Sample in-memory data store for to-do tasks
let todos = [
  { id: 1, task: 'Learn Node.js', completed: false },
  { id: 2, task: 'Build a REST API', completed: false },
  { id: 3, task: 'Write unit tests', completed: false },
  { id: 4, task: 'Deploy application', completed: true },
  { id: 5, task: 'Document API endpoints', completed: false },
];
app.set('view engine', 'pug');
app.use(bodyParser.urlencoded({ extended: true }));

// Get all to-do tasks
app.get('/todos', (req, res) => {
  res.render('todos', { todos });
});

// Add new task
app.post('/todos', (req, res) => {
  const { task, completed } = req.body;

  if (!task) {
    return res.status(400).json({ error: 'Task content is required' });
  }

  const newTask = {
    id: todos.length ? todos[todos.length - 1].id + 1 : 1,
    task,
    completed: completed || false,
  };

  todos.push(newTask);
  res.render('todos', { todos });
  console.log(todos);
});

// Update task by id
app.put('/todos/:id', (req, res) => {
  const taskId = parseInt(req.params.id);
  const { task, completed } = req.body;

  const taskIndex = todos.findIndex((todo) => todo.id === taskId);

  if (taskIndex === -1) {
    return res.status(404).json({ error: 'Task not found' });
  }

  if (task !== undefined) todos[taskIndex].task = task;
  if (completed !== undefined) todos[taskIndex].completed = completed;

  res.json({ message: 'Task updated successfully', task: todos[taskIndex] });
});

// Delete task by id
app.delete('/todos/:id', (req, res) => {
  const taskId = parseInt(req.params.id);
  const taskIndex = todos.findIndex((todo) => todo.id === taskId);

  if (taskIndex === -1) {
    return res.status(404).json({ error: 'Task not found' });
  }

  const deletedTask = todos.splice(taskIndex, 1)[0];
  res.json({ message: 'Task deleted successfully', task: deletedTask });
});
app.listen(80, () => {
  console.log('Server is running on http://localhost:80');
});
