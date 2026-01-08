const express = require("express");
const app = express();
const port = 3000;
const fs = require("fs");

app.get("/", (req, res) => {
  fs.readFile("orders.json", "utf8", (err, data) => {
    if (err) {
      res.status(500).send("Error reading orders file");
      return;
    }
    const orders = JSON.parse(data);
    res.json(orders);
  });
});

app.listen(port, () => {
  console.log(`Listening at http://localhost:${port}`);
});
