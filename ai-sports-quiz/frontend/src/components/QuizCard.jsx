import React from "react";
import "./QuizCard.css";

function QuizCard({ question, index }) {
  return (
    <div className="quiz-card">
      <h2 className="question">
        Q{index + 1}. {question.question}
      </h2>

      <div className="options">
        <div className="option">
          <strong>A.</strong> {question.options.A}
        </div>

        <div className="option">
          <strong>B.</strong> {question.options.B}
        </div>

        <div className="option">
          <strong>C.</strong> {question.options.C}
        </div>

        <div className="option">
          <strong>D.</strong> {question.options.D}
        </div>
      </div>

      <div className="answer">
        <h3>✅ Correct Answer</h3>
        <p>{question.answer}</p>
      </div>

      <div className="explanation">
        <h3>📖 Explanation</h3>
        <p>{question.explanation}</p>
      </div>
    </div>
  );
}

export default QuizCard;