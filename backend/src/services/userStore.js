import { v4 as uuid } from "uuid";
import bcrypt from "bcryptjs";

const users = new Map();

export const createUser = async ({ email, password, name }) => {
  if (users.has(email)) {
    throw new Error("User already exists");
  }

  const id = uuid();
  const hashedPassword = await bcrypt.hash(password, 10);

  const user = {
    id,
    email,
    name,
    password: hashedPassword,
    history: []
  };

  users.set(email, user);

  return { id, email, name };
};

export const validateUser = async ({ email, password }) => {
  const user = users.get(email);
  if (!user) {
    return null;
  }

  const isValid = await bcrypt.compare(password, user.password);
  if (!isValid) {
    return null;
  }

  return { id: user.id, email: user.email, name: user.name };
};

export const addHistoryEntry = (email, entry) => {
  const user = users.get(email);
  if (!user) return;
  user.history.push(entry);
};

export const getHistory = (email) => {
  const user = users.get(email);
  if (!user) return [];
  return user.history.slice(-20).reverse();
};

