import React, { useEffect, useState } from 'react';
import api from '../services/api';
import './CodeExplorer.css';

function CodeExplorer({ analysisId }) {
  const [modules, setModules] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [expandedModules, setExpandedModules] = useState({});

  useEffect(() => {
    const fetchModules = async () => {
      try {
        const response = await api.get(`/analyze/${analysisId}`);
        setModules(response.data.modules || []);
      } catch (err) {
        setError('Failed to fetch code analysis');
      } finally {
        setLoading(false);
      }
    };

    fetchModules();
  }, [analysisId]);

  const toggleModule = (moduleName) => {
    setExpandedModules((prev) => ({
      ...prev,
      [moduleName]: !prev[moduleName],
    }));
  };

  if (loading) {
    return <div className="loading">Loading code structure...</div>;
  }

  if (error) {
    return <div className="error">{error}</div>;
  }

  if (modules.length === 0) {
    return <div className="no-data">No modules found</div>;
  }

  return (
    <div className="code-explorer">
      <h2>Code Structure</h2>
      <div className="modules-list">
        {modules.map((module, idx) => (
          <div key={idx} className="module-item">
            <div
              className="module-header"
              onClick={() => toggleModule(module.name)}
            >
              <span className="toggle-icon">
                {expandedModules[module.name] ? '▼' : '▶'}
              </span>
              <span className="module-name">{module.name}</span>
              <span className="module-language">{module.language}</span>
            </div>

            {expandedModules[module.name] && (
              <div className="module-content">
                {module.exports && module.exports.length > 0 && (
                  <div className="module-section">
                    <h4>📤 Exports ({module.exports.length})</h4>
                    <ul>
                      {module.exports.map((exp, i) => (
                        <li key={i}>{exp}</li>
                      ))}
                    </ul>
                  </div>
                )}

                {module.imports && module.imports.length > 0 && (
                  <div className="module-section">
                    <h4>📥 Imports ({module.imports.length})</h4>
                    <ul>
                      {module.imports.slice(0, 5).map((imp, i) => (
                        <li key={i}>{imp}</li>
                      ))}
                      {module.imports.length > 5 && (
                        <li className="more">
                          ... and {module.imports.length - 5} more
                        </li>
                      )}
                    </ul>
                  </div>
                )}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

export default CodeExplorer;
