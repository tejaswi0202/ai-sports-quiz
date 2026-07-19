import React from "react";

function QuizForm({
  sport,
  setSport,
  difficulty,
  setDifficulty,
  onGenerate,
  loading,
}) {
  return (
    <div className="quiz-form">
      <h2>Generate Sports Quiz</h2>

      <div className="form-group">
        <label>Select Sport</label>
        <select
          value={sport}
          onChange={(e) => setSport(e.target.value)}
        >
          <option value="Cricket">Cricket</option>
          <option value="Football">Football</option>
          <option value="Basketball">Basketball</option>
          <option value="Tennis">Tennis</option>
          <option value="Badminton">Badminton</option>
        </select>
      </div>

      <div className="form-group">
        <label>Select Difficulty</label>
        <select
          value={difficulty}
          onChange={(e) => setDifficulty(e.target.value)}
        >
          <option value="Easy">Easy</option>
          <option value="Medium">Medium</option>
          <option value="Hard">Hard</option>
        </select>
      </div>

      <button
        onClick={onGenerate}
        disabled={loading}
        className="generate-btn"
      >
        {loading ? "Generating..." : "Generate Quiz"}
      </button>
    </div>
  );
}

export default QuizForm;