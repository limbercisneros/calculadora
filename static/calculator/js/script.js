(() => {
  const calculator = document.querySelector('.calculator');
  const display = document.getElementById('display');
  const buttons = document.querySelector('.buttons');

  if (!calculator || !display || !buttons) {
    return;
  }

  const calculateUrl = calculator.dataset.calculateUrl;

  function getCsrfToken() {
    const tokenInput = calculator.querySelector('[name=csrfmiddlewaretoken]');
    if (tokenInput) {
      return tokenInput.value;
    }
    const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : '';
  }

  function appendValue(value) {
    display.value = display.value === '0' || display.value === 'Error'
      ? value
      : display.value + value;
  }

  function clearDisplay() {
    display.value = '';
  }

  function backspace() {
    if (display.value === 'Error') {
      display.value = '';
      return;
    }
    display.value = display.value.slice(0, -1);
  }

  async function calculate() {
    const expression = display.value.trim();
    if (!expression) {
      return;
    }

    const body = new URLSearchParams({ expression });

    try {
      const response = await fetch(calculateUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8',
          'X-CSRFToken': getCsrfToken(),
        },
        body,
      });

      const data = await response.json();
      display.value = response.ok ? data.result : 'Error';
    } catch {
      display.value = 'Error';
    }
  }

  buttons.addEventListener('click', (event) => {
    const button = event.target.closest('button');
    if (!button) {
      return;
    }

    const { action, value } = button.dataset;
    if (action === 'append' && value) {
      appendValue(value);
    } else if (action === 'clear') {
      clearDisplay();
    } else if (action === 'backspace') {
      backspace();
    } else if (action === 'calculate') {
      calculate();
    }
  });

  document.addEventListener('keydown', (event) => {
    if (event.target.matches('input:not([readonly]), textarea, select')) {
      return;
    }

    const allowedKeys = '0123456789+-*/().%';
    if (allowedKeys.includes(event.key)) {
      appendValue(event.key);
    } else if (event.key === 'Enter') {
      event.preventDefault();
      calculate();
    } else if (event.key === 'Backspace') {
      event.preventDefault();
      backspace();
    } else if (event.key === 'Escape' || (event.key.toLowerCase() === 'c' && (event.ctrlKey || event.metaKey))) {
      clearDisplay();
    }
  });
})();
