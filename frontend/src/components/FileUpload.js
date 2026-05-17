import React, { useState } from 'react';
import api from '../services/api';
import './FileUpload.css';

function FileUpload({ onUploadSuccess, onUploadError, onUploadStart, loading }) {
  const [dragActive, setDragActive] = useState(false);

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    const files = e.dataTransfer.files;
    uploadFiles(files);
  };

  const handleChange = (e) => {
    const files = e.target.files;
    uploadFiles(files);
  };

  const uploadFiles = async (files) => {
    if (files.length === 0) return;

    onUploadStart();

    try {
      const formData = new FormData();
      for (let i = 0; i < files.length; i++) {
        formData.append('files', files[i]);
      }

      const response = await api.post('/upload', formData);
      onUploadSuccess(response.data.analysis_id);
    } catch (error) {
      onUploadError(
        error.response?.data?.error || 'Error uploading files. Please try again.'
      );
    }
  };

  return (
    <div className="file-upload">
      <div
        className={`upload-area ${dragActive ? 'active' : ''}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <div className="upload-content">
          <div className="upload-icon">📁</div>
          <h2>Upload Your Codebase</h2>
          <p>Drag and drop files here, or click to select</p>
          <p className="supported">Supported: Python, JavaScript, TypeScript, Java</p>

          <input
            type="file"
            multiple
            onChange={handleChange}
            disabled={loading}
            id="file-input"
            style={{ display: 'none' }}
          />
          <label htmlFor="file-input" className="upload-button">
            {loading ? 'Analyzing...' : 'Choose Files'}
          </label>
        </div>
      </div>

      <div className="info-box">
        <h3>How it works:</h3>
        <ol>
          <li>Upload Python, JavaScript, TypeScript, or Java files</li>
          <li>AI analyzes the code structure and dependencies</li>
          <li>Get instant architecture explanations</li>
          <li>Understand module relationships at a glance</li>
        </ol>
      </div>
    </div>
  );
}

export default FileUpload;
