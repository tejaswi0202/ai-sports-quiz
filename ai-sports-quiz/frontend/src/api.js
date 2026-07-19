import axios from "axios";

// FastAPI Backend URL
const API = axios.create({
  baseURL: "http://localhost:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

// Generate Quiz
export const generateQuiz = async (sport, difficulty) => {
  try {
    const response = await API.post("/generate", {
      sport,
      difficulty,
    });

    return response.data;
  } catch (error) {
    console.error("Generate Quiz Error:", error);
    throw error;
  }
};

// Regenerate Quiz
export const regenerateQuiz = async (sport, difficulty) => {
  try {
    const response = await API.post("/regenerate", {
      sport,
      difficulty,
    });

    return response.data;
  } catch (error) {
    console.error("Regenerate Quiz Error:", error);
    throw error;
  }
};