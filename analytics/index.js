const express = require('express');
const app = express();

app.get('/health', (req, res) => {
  res.json({status: 'ok', service: 'analytics'});
});

app.listen(3000, () => console.log('Analytics service listening on 3000'));
