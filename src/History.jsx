import { useState, useEffect, useImperativeHandle, forwardRef } from 'react';
import { getHistory, deleteHistory as deleteHistoryAPI } from './api';
import './History.css';

const History = forwardRef((props, ref) => {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const loadHistory = async () => {
    try {
      setLoading(true);
      setError('');
      const data = await getHistory();
      setHistory(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useImperativeHandle(ref, () => ({
    refresh: loadHistory
  }));

  useEffect(() => {
    loadHistory();
  }, []);

  const handleDelete = async () => {
    if (!window.confirm('确定要清除所有历史记录吗？')) {
      return;
    }

    try {
      await deleteHistoryAPI();
      await loadHistory();
    } catch (err) {
      alert(`删除失败: ${err.message}`);
    }
  };

  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleString('zh-CN');
  };

  return (
    <div className="history-section">
      <div className="history-header">
        <h1>历史记录</h1>
        <button className="btn-delete-history" onClick={handleDelete}>
          清除历史
        </button>
      </div>
      <div className="history-container">
        {loading && <div className="loading">加载中...</div>}
        {error && <div className="error-message">错误: {error}</div>}
        {!loading && !error && history.length === 0 && (
          <div className="empty-history">暂无历史记录</div>
        )}
        {!loading &&
          !error &&
          history.map((item) => (
            <div key={item.id} className="history-item">
              <div>
                <div className="history-expr">{item.expr}</div>
                <div className="history-time">{formatTime(item.timestamp)}</div>
              </div>
              <div className="history-result">= {item.result}</div>
            </div>
          ))}
      </div>
    </div>
  );
});

History.displayName = 'History';

export default History;

