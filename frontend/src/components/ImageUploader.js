import React, { useRef } from "react";

const ImageUploader = ({ onUpload }) => {
  const inputRef = React.useRef();

  const handleFileChange = (event) => {
    const file = event.target.files[0];
    if (file && file.type.startsWith("image/")) {
      onUpload(file);
    } else {
      alert("Please upload a valid image file.");
    }
  };

  return (
    <div style={{ margin: "20px 0" }}>
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        style={{ display: "none" }}
        onChange={handleFileChange}
      />
      <button
        style={{
          backgroundColor: "#4CAF50",
          color: "white",
          padding: "15px 30px",
          fontSize: "16px",
          border: "none",
          borderRadius: "10px",
          cursor: "pointer",
        }}
        onClick={() => inputRef.current.click()}
      >
        Upload Your Crop Photo
      </button>
    </div>
  );
};

export default ImageUploader;
