const express = require("express");
// it will work
const app = express();
const PORT = process.env.PORT || 3000;

app.get("/", (req, res) => {
  res.json({ status: "ok", message: "CI/CD lint test passed" });
});

app.get("/health", (req, res) => {
  res.status(200).send("Healthy");
});

if (require.main === module) {
  app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
  });
}

module.exports = app;
