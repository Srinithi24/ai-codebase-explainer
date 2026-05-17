import React, { useEffect, useState } from 'react';
import api from '../services/api';
import './AnalysisResults.css';

function AnalysisResults({ analysisId }) {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('architecture');

  useEffect(() => {
    const fetchResults = async () => {
      try {
        const response = await api.get(`/results/${analysisId}`);
        setResults(response.data);
      } catch (err) {
        setError('Failed to fetch analysis results');
      } finally {
        setLoading(false);
      }
    };

    fetchResults();
  }, [analysisId]);

  if (loading) {
    return <div className="loading">Loading analysis results...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (!results) {
    return <div>No results available</div>;
  }

  return (
    <div className="analysis-results">
      <h2>Analysis Results</h2>

      <div className="tabs">
        <button
          className={`tab ${activeTab === 'architecture' ? 'active' : ''}`}
          onClick={() => setActiveTab('architecture')}
        >
          Architecture
        </button>
        <button
          className={`tab ${activeTab === 'dependencies' ? 'active' : ''}`}
          onClick={() => setActiveTab('dependencies')}
        >
          Dependencies
        </button>
        <button
          className={`tab ${activeTab === 'stats' ? 'active' : ''}`}
          onClick={() => setActiveTab('stats')}
        >
          Statistics
        </button>
      </div>

      <div className="tab-content">
        {activeTab === 'architecture' && (
          <div className="section">
            <h3>Architecture Overview</h3>
            <div className="content-box">
              {results.architecture ? (
                <p>{results.architecture}</p>
              ) : (
                <p className="placeholder">Architecture analysis not available</p>
              )}
            </div>
          </div>
        )}

        {activeTab === 'dependencies' && (
          <div className="section">
            <h3>Module Dependencies</h3>
            <div className="content-box">
              {results.dependencies ? (
                <pre>{JSON.stringify(results.dependencies, null, 2)}</pre>
              ) : (
                <p className="placeholder">Dependency analysis not available</p>
              )}
            </div>
          </div>
        )}

        {activeTab === 'stats' && (
          <div className="section">
            <h3>Codebase Statistics</h3>
            <div className="stats-grid">
              <div className="stat-item">
                <div className="stat-value">{results.modules_count}</div>
                <div className="stat-label">Modules Analyzed</div>
              </div>
              <div className="stat-item">
                <div className="stat-value">
                  {results.languages ? results.languages.join(', ') : 'N/A'}
                </div>
                <div className="stat-label">Languages</div>
              </div>
              <div className="stat-item">
                <div className="stat-value">
                  {new Date(results.created_at).toLocaleDateString()}
                </div>
                <div className="stat-label">Analysis Date</div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default AnalysisResults;
