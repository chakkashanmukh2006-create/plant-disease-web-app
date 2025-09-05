import React from "react";

const DiagnosisCard = ({ diagnosis }) => (
  <div
    style={{
      backgroundColor: "#e8f5e9",
      padding: "20px",
      borderRadius: "10px",
      marginTop: "20px",
      boxShadow: "0 4px 8px rgba(0,0,0,0.1)",
    }}
  >
    <h2>Diagnosis: {diagnosis.diagnosis}</h2>
    <p>Confidence: {(diagnosis.confidence * 100).toFixed(2)}%</p>
    <p>Remedy: {diagnosis.remedy}</p>
  </div>
);

export default DiagnosisCard;
