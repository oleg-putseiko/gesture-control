module.exports = [
  {
    type: 'input',
    name: 'filename',
    message: 'Plugin filename (e.g., arrow_left):',
    validate: (val) => val.trim() !== '' || 'Filename is required',
  },
  {
    type: 'input',
    name: 'plugin_name',
    message: 'Plugin name (e.g., Arrow Left):',
    validate: (val) => val.trim() !== '' || 'Plugin name is required',
  },
  {
    type: 'input',
    name: 'description',
    message: 'Short description (optional, press Enter to skip):',
  },
];
