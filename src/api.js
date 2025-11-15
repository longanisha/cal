// API服务文件
// 在生产环境中使用相对路径，在开发环境中使用localhost
const API_BASE_URL = import.meta.env.PROD ? '' : 'http://localhost:8000';

/**
 * 计算表达式
 * @param {string} expr - 数学表达式
 * @returns {Promise<{result: number, expr: string}>}
 */
export async function calculate(expr) {
  const response = await fetch(`${API_BASE_URL}/calculate`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ expr }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || '计算错误');
  }

  return response.json();
}

/**
 * 获取计算历史
 * @returns {Promise<Array>}
 */
export async function getHistory() {
  const response = await fetch(`${API_BASE_URL}/history`);
  
  if (!response.ok) {
    throw new Error('获取历史记录失败');
  }

  return response.json();
}

/**
 * 删除所有历史记录
 * @returns {Promise<void>}
 */
export async function deleteHistory() {
  const response = await fetch(`${API_BASE_URL}/history`, {
    method: 'DELETE',
  });

  if (!response.ok) {
    throw new Error('删除历史记录失败');
  }

  return response.json();
}

