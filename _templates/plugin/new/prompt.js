module.exports = [
  {
    type: 'input',
    name: 'filename',
    message: 'Plugin filename (e.g., swipe_right):',
    validate: (val) => val.trim() !== '' || 'Filename is required',
  },
  {
    type: 'input',
    name: 'plugin_name',
    message: 'Gesture name (optional, press Enter to skip):',
  },
  {
    type: 'input',
    name: 'description',
    message: 'Short description (optional, press Enter to skip):',
  },
];
