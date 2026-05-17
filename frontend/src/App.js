import React, { useState } from 'react';
import './App.css';
import FileUpload from './components/FileUpload';
import AnalysisResults from './components/AnalysisResults';
import CodeExplorer from './components/CodeExplorer';

function App() {
  const [analysisId, setAnalysisId] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleUploadSuccess = (id) => {
    setAnalysisId(id);
    setLoading(false);
    setError(null);
  };

  const handleUploadError = (errorMsg) => {
    setError(errorMsg);
    setLoading(false);
  };

  const handleUploadStart = () => {
    setLoading(true);
    setError(null);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🔍 AI Codebase Explainer</h1>
        <p>Understand your codebase with AI-powered analysis</p>
      </header>

      <main className="App-main">
        {!analysisId ? (
          <>
            <FileUpload
              onUploadSuccess={handleUploadSuccess}
              onUploadError={handleUploadError}
              onUploadStart={handleUploadStart}
              loading={loading}
            />
            {error && <div className="error-message">{error}</div>}
          </>
        ) : (
          <>
            <button
              className="back-button"
              onClick={() => {
                setAnalysisId(null);
                setError(null);
              }}
            >
              ← Upload New Codebase
            </button>
            <div className="results-container">
              <CodeExplorer analysisId={analysisId} />
              <AnalysisResults analysisId={analysisId} />
            </div>
          </>
        )}
      </main>

      <footer className="App-footer">
        <p>Built to help developers understand legacy codebases faster</p>
      </footer>
    </div>
  );
}

export default App;
