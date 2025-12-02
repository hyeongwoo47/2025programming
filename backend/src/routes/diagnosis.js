import express from "express";
import multer from "multer";
import { addHistoryEntry } from "../services/userStore.js";
import { guides } from "../data/guides.js";
import { findNearbyRepairShops } from "../data/repairShops.js";

const router = express.Router();
const upload = multer({ storage: multer.memoryStorage(), limits: { fileSize: 5 * 1024 * 1024 } });

const classifySeverity = (confidence) => {
  if (confidence >= 0.7) return "high";
  if (confidence >= 0.4) return "medium";
  return "low";
};

const mockAiDiagnosis = ({ description }) => {
  const text = (description || "").toLowerCase();

  if (text.includes("screen") || text.includes("display")) {
    return {
      label: "Screen flickering",
      confidence: 0.65,
      probableCauses: ["Loose display connector", "Driver conflict", "Damaged panel"],
      recommendedActions: ["Check cable seating", "Update GPU drivers", "Consider panel replacement"],
      guideId: "screen-flicker"
    };
  }

  if (text.includes("battery") || text.includes("charge")) {
    return {
      label: "Battery not charging",
      confidence: 0.75,
      probableCauses: ["Faulty charger", "Damaged charging port", "Battery degradation"],
      recommendedActions: ["Inspect cable", "Clean charging port", "Run battery health check"],
      guideId: "battery-issues"
    };
  }

  return {
    label: "General hardware issue",
    confidence: 0.35,
    probableCauses: ["Unknown failure", "Loose connections", "Firmware bug"],
    recommendedActions: ["Power cycle device", "Check for firmware updates", "Consult service center"],
    guideId: "generic-troubleshoot"
  };
};

router.post(
  "/run",
  upload.single("photo"),
  (req, res) => {
    const { description, email, location } = req.body || {};

    if (!description && !req.file) {
      return res.status(400).json({ error: "Provide a description or upload a photo" });
    }

    const analysis = mockAiDiagnosis({ description });
    const severity = classifySeverity(analysis.confidence);
    const guide = guides.get(analysis.guideId);
    const repairOptions = severity === "high" ? findNearbyRepairShops(location) : [];

    const response = {
      diagnosisId: Date.now().toString(36),
      label: analysis.label,
      severity,
      confidence: analysis.confidence,
      probableCauses: analysis.probableCauses,
      recommendedActions: analysis.recommendedActions,
      guide,
      repairOptions
    };

    if (email) {
      addHistoryEntry(email, {
        timestamp: new Date().toISOString(),
        ...response
      });
    }

    return res.json(response);
  }
);

export default router;

