import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [skills, setSkills] = useState("");
  const [goal, setGoal] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!resume || !skills || !goal || !question) {
      alert("Please upload resume and fill all fields");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("skills", skills);
    formData.append("goal", goal);
    formData.append("question", question);

    try {
      setLoading(true);
      setAnswer("");

      const response = await axios.post(
        "http://127.0.0.1:8000/career-advice",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      setAnswer(response.data.answer);
    } catch (error) {
      console.error(error);
      alert("Error getting career advice. Check backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="card">
        <h1>AI Career Twin</h1>
        <p>Upload your resume and ask a career decision question.</p>

        <form onSubmit={handleSubmit}>
          <label>Upload Resume PDF</label>

          <div className="file-upload">
            <input
              id="resume-upload"
              type="file"
              accept=".pdf"
              onChange={(e) => setResume(e.target.files[0])}
            />

            <label htmlFor="resume-upload" className="file-label">
              Upload Resume
            </label>

            <span className="file-name">
              {resume ? resume.name : "No file selected"}
            </span>
          </div>

          <label>Skills</label>
          <textarea
            placeholder="Example: Python, SQL, FastAPI, AWS"
            value={skills}
            onChange={(e) => setSkills(e.target.value)}
          />

          <label>Career Goal</label>
          <input
            type="text"
            placeholder="Example: Become an AI Engineer"
            value={goal}
            onChange={(e) => setGoal(e.target.value)}
          />

          <label>Decision Question</label>
          <textarea
            placeholder="Example: Should I learn Kubernetes or LLMs first?"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />

          <button type="submit" disabled={loading}>
            {loading ? "Thinking..." : "Get Career Advice"}
          </button>
        </form>

        {answer && (
          <div className="answer">
            <h2>AI Response</h2>
            <pre>{answer}</pre>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;