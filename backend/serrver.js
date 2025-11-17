const express = require('express');
const mongoose = require('mongoose');
const todoRoutes = require('./routes/todo');
const app = express();

app.use(express.json());
app.use('/', todoRoutes);

mongoose.connect('mongodb://localhost:27017/tododb', {
  useNewUrlParser: true,
  useUnifiedTopology: true
}).then(() => {
  console.log('MongoDB connected');
  app.listen(3000, () => console.log('Server running on port 3000'));
}).catch(err => console.error(err));