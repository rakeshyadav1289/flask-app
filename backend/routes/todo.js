const express = require('express');
const router = express.Router();
const mongoose = require('mongoose');

// Define schema
const ToDoSchema = new mongoose.Schema({
  itemName: String,
  itemDescription: String
});
const ToDo = mongoose.model('ToDo', ToDoSchema);

// POST route
router.post('/submittodoitem', async (req, res) => {
  const { itemName, itemDescription } = req.body;
  try {
    const newItem = new ToDo({ itemName, itemDescription });
    await newItem.save();
    res.json({ message: 'To-Do item saved successfully!' });
  } catch (err) {
    res.status(500).json({ error: 'Failed to save item' });
  }
});

module.exports = router;