var express = require('express');
var router = express.Router();
var axios = require('axios')

router.post('/data', async function(req, res, next) {
  console.log(req.body)
  const response = await axios.post("https://f95ddad73595.ngrok-free.app/sensor/", req.body);

    console.log("Response:", response.data);
  
  res.send({ message : 'good data'});
})

module.exports = router;
