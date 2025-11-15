import { useRef } from 'react';
import Calculator from './Calculator';
import History from './History';
import './App.css';

function App() {
  const historyRef = useRef();

  const handleCalculate = () => {
    // 触发历史记录刷新
    if (historyRef.current) {
      historyRef.current.refresh();
    }
  };

  return (
    <div className="app">
      <div className="container">
        <Calculator onCalculate={handleCalculate} />
        <History ref={historyRef} />
      </div>
    </div>
  );
}

export default App;

