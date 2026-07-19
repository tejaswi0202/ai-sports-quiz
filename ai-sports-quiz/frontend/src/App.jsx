import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [sport, setSport] = useState("Cricket");
  const [difficulty, setDifficulty] = useState("Easy");
  const [quiz, setQuiz] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generateQuiz = async () => {
    setLoading(true);
    setError("");

    try {
      const response = await axios.post(
        "http://localhost:8000/generate",
        {
          sport,
          difficulty,
        }
      );

      setQuiz(response.data.questions);
    } catch (err) {
      console.error(err);
      setError("Failed to generate quiz.");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <h1>🏆 AI Sports Quiz Generator</h1>

      <div className="form-container">
        <div>
          <label>Sport</label>

          <select
            value={sport}
            onChange={(e) => setSport(e.target.value)}
          >
            <option>Cricket</option>
            <option>Football</option>
            <option>Basketball</option>
            <option>Tennis</option>
            <option>Badminton</option>
          </select>
        </div>

        <div>
          <label>Difficulty</label>

          <select
            value={difficulty}
            onChange={(e) => setDifficulty(e.target.value)}
          >
            <option>Easy</option>
            <option>Medium</option>
            <option>Hard</option>
          </select>
        </div>

        <button onClick={generateQuiz}>
          Generate Quiz
        </button>
      </div>

      {loading && <h2>Generating Quiz...</h2>}

      {error && <p>{error}</p>}

      {quiz.length > 0 && (
        <div className="quiz-container">
          {quiz.map((q, index) => (
            <div key={index} className="quiz-card">

              <h2>
                Q{index + 1}. {q.question}
              </h2>

              <div className="options">

                <p>
                  <strong>A.</strong> {q.options.A}
                </p>

                <p>
                  <strong>B.</strong> {q.options.B}
                </p>

                <p>
                  <strong>C.</strong> {q.options.C}
                </p>

                <p>
                  <strong>D.</strong> {q.options.D}
                </p>

              </div>

              <h3>
                ✅ Correct Answer : {q.answer}
              </h3>

              <p>
                <strong>Explanation :</strong> {q.explanation}
              </p>

            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;