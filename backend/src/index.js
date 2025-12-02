import express from "express";
import cors from "cors";
import dotenv from "dotenv";

import authRouter from "./routes/auth.js";
import diagnosisRouter from "./routes/diagnosis.js";
import historyRouter from "./routes/history.js";

dotenv.config();

const app = express();

app.use(cors());
app.use(express.json());

app.get("/", (_req, res) => {
  res.json({ status: "ok", service: "ElectroAid API" });
});

app.use("/api/auth", authRouter);
app.use("/api/diagnosis", diagnosisRouter);
app.use("/api/history", historyRouter);

const PORT = process.env.PORT || 4000;

app.listen(PORT, () => {
  // eslint-disable-next-line no-console
  console.log(`ElectroAid backend listening on http://localhost:${PORT}`);
});

