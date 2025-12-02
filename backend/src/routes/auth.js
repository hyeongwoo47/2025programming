import express from "express";
import jwt from "jsonwebtoken";

import { createUser, validateUser } from "../services/userStore.js";

const router = express.Router();
const JWT_SECRET = process.env.JWT_SECRET || "electroaid-secret";
const TOKEN_TTL = "2h";

const signToken = (payload) =>
  jwt.sign(payload, JWT_SECRET, {
    expiresIn: TOKEN_TTL
  });

router.post("/register", async (req, res) => {
  const { email, password, name } = req.body || {};

  if (!email || !password || !name) {
    return res.status(400).json({ error: "Missing name, email, or password" });
  }

  try {
    const user = await createUser({ email, password, name });
    const token = signToken({ email: user.email, id: user.id });

    return res.status(201).json({ user, token });
  } catch (error) {
    return res.status(409).json({ error: error.message });
  }
});

router.post("/login", async (req, res) => {
  const { email, password } = req.body || {};

  if (!email || !password) {
    return res.status(400).json({ error: "Missing email or password" });
  }

  try {
    const user = await validateUser({ email, password });
    if (!user) {
      return res.status(401).json({ error: "Invalid email or password" });
    }

    const token = signToken({ email: user.email, id: user.id });
    return res.json({ user, token });
  } catch (error) {
    return res.status(500).json({ error: error.message });
  }
});

export default router;

