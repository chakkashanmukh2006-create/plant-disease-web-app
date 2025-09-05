import React, { useState } from "react";
import NavBar from "./components/NavBar";
import ImageUploader from "./components/ImageUploader";
import DiagnosisCard from "./components/DiagnosisCard";
import { speakEnglish } from "./utils/TTS";

function App() {
  const [diagnosis, setDiagnosis] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleImageUpload = async (file) => {
    setLoading(true);
    setDiagnosis(null);
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://localhost:8000/predict", {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      setDiagnosis(data);
      speakEnglish(`Your plant is diagnosed with ${data.diagnosis}`);
    } catch (err) {
      alert("Service unavailable, please try later.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <NavBar />
      <main style={{ padding: "20px", maxWidth: 600, margin: "auto" }}>
        <ImageUploader onUpload={handleImageUpload} />
        {loading && <p>Processing...</p>}
        {diagnosis && <DiagnosisCard diagnosis={diagnosis} />}
      </main>
    </>
  );
}

export default App;
