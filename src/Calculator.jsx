import { useState, useEffect, useRef, useCallback } from 'react';
import { calculate } from './api';
import './Calculator.css';

function Calculator({ onCalculate }) {
  const [display, setDisplay] = useState('0');
  const [error, setError] = useState('');
  const [isCalculating, setIsCalculating] = useState(false);
  const displayRef = useRef(display);
  const onCalculateRef = useRef(onCalculate);

  // 保持ref与state同步
  useEffect(() => {
    displayRef.current = display;
  }, [display]);

  useEffect(() => {
    onCalculateRef.current = onCalculate;
  }, [onCalculate]);

  const handleInput = useCallback((value) => {
    setError('');
    setDisplay((prev) => {
      if (prev === '0' && value !== '.') {
        return value;
      }
      return prev + value;
    });
  }, []);

  const handleClear = useCallback(() => {
    setDisplay('0');
    setError('');
  }, []);

  const handleBackspace = useCallback(() => {
    setDisplay((prev) => {
      if (prev.length > 1) {
        return prev.slice(0, -1);
      }
      return '0';
    });
  }, []);

  const handleCalculate = useCallback(async () => {
    const currentDisplay = displayRef.current;
    if (currentDisplay === '0' || currentDisplay === '') {
      return;
    }

    setIsCalculating(true);
    setError('');

    try {
      const result = await calculate(currentDisplay);
      setDisplay(String(result.result));
      if (onCalculateRef.current) {
        onCalculateRef.current();
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setIsCalculating(false);
    }
  }, []);

  useEffect(() => {
    const handleKeyPress = (e) => {
      // 如果用户正在输入框中输入，不处理键盘事件
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA') {
        return;
      }

      const key = e.key;

      if (key >= '0' && key <= '9') {
        e.preventDefault();
        handleInput(key);
      } else if (key === '.') {
        e.preventDefault();
        handleInput('.');
      } else if (key === '+' || key === '-' || key === '*' || key === '/') {
        e.preventDefault();
        handleInput(key);
      } else if (key === '(' || key === ')') {
        e.preventDefault();
        handleInput(key);
      } else if (key === 'Enter' || key === '=') {
        e.preventDefault();
        handleCalculate();
      } else if (key === 'Escape' || (key === 'c' && !e.ctrlKey && !e.metaKey)) {
        e.preventDefault();
        handleClear();
      } else if (key === 'Backspace') {
        // Backspace 只在非输入元素时处理
        if (e.target === document.body || e.target.tagName === 'DIV') {
          e.preventDefault();
          handleBackspace();
        }
      }
    };

    window.addEventListener('keydown', handleKeyPress);
    return () => {
      window.removeEventListener('keydown', handleKeyPress);
    };
  }, [handleInput, handleClear, handleBackspace, handleCalculate]);

  return (
    <div className="calculator-section">
      <h1>计算器</h1>
      <div className="display">{display}</div>
      {error && <div className="error-message">错误: {error}</div>}
      <div className="buttons">
        <button className="btn-clear" onClick={handleClear}>
          C
        </button>
        <button className="btn-operator" onClick={() => handleInput('(')}>
          (
        </button>
        <button className="btn-operator" onClick={() => handleInput(')')}>
          )
        </button>
        <button className="btn-operator" onClick={() => handleInput('/')}>
          /
        </button>

        <button className="btn-number" onClick={() => handleInput('7')}>
          7
        </button>
        <button className="btn-number" onClick={() => handleInput('8')}>
          8
        </button>
        <button className="btn-number" onClick={() => handleInput('9')}>
          9
        </button>
        <button className="btn-operator" onClick={() => handleInput('*')}>
          ×
        </button>

        <button className="btn-number" onClick={() => handleInput('4')}>
          4
        </button>
        <button className="btn-number" onClick={() => handleInput('5')}>
          5
        </button>
        <button className="btn-number" onClick={() => handleInput('6')}>
          6
        </button>
        <button className="btn-operator" onClick={() => handleInput('-')}>
          -
        </button>

        <button className="btn-number" onClick={() => handleInput('1')}>
          1
        </button>
        <button className="btn-number" onClick={() => handleInput('2')}>
          2
        </button>
        <button className="btn-number" onClick={() => handleInput('3')}>
          3
        </button>
        <button className="btn-operator" onClick={() => handleInput('+')}>
          +
        </button>

        <button className="btn-number btn-zero" onClick={() => handleInput('0')}>
          0
        </button>
        <button className="btn-number" onClick={() => handleInput('.')}>
          .
        </button>
        <button
          className="btn-equals"
          onClick={handleCalculate}
          disabled={isCalculating}
        >
          {isCalculating ? '计算中...' : '='}
        </button>
      </div>
    </div>
  );
}

export default Calculator;

