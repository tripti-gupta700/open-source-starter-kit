const display = document.getElementById("display");
const buttons = document.querySelectorAll(".btn");
let currentValue = "0";
let hasResult = false;

function updateDisplay(value) {
  display.textContent = value;
}

function sanitizeExpression(expression) {
  return expression.replace(/[^0-9.+\-*/()%]/g, "");
}

function calculate(expression) {
  try {
    const sanitized = sanitizeExpression(expression);
    const result = Function(`"use strict"; return (${sanitized})`)();
    return Number.isFinite(result) ? result : "Error";
  } catch {
    return "Error";
  }
}

function processInput(value) {
  if (value === "clear") {
    currentValue = "0";
    hasResult = false;
  } else if (value === "negate") {
    if (currentValue === "0" || currentValue === "Error") {
      return;
    }
    if (currentValue.startsWith("-")) {
      currentValue = currentValue.slice(1);
    } else {
      currentValue = `-${currentValue}`;
    }
  } else if (value === "percent") {
    if (currentValue === "Error") {
      return;
    }
    const percentage = calculate(`${currentValue} / 100`);
    currentValue = percentage.toString();
    hasResult = true;
  } else if (value === "=") {
    currentValue = calculate(currentValue).toString();
    hasResult = true;
  } else {
    if (hasResult && /[0-9.]/.test(value)) {
      currentValue = value;
      hasResult = false;
    } else if (currentValue === "0" && /[0-9]/.test(value)) {
      currentValue = value;
    } else {
      currentValue = `${currentValue}${value}`;
    }
  }

  updateDisplay(currentValue);
}

buttons.forEach((button) => {
  button.addEventListener("click", () => {
    processInput(button.dataset.value);
  });
});

const keyboardMap = {
  Escape: "clear",
  c: "clear",
  C: "clear",
  p: "percent",
  P: "percent",
  n: "negate",
  N: "negate",
  Enter: "=",
  "=": "=",
  ".": ".",
  "/": "/",
  "*": "*",
  "-": "-",
  "+": "+",
  0: "0",
  1: "1",
  2: "2",
  3: "3",
  4: "4",
  5: "5",
  6: "6",
  7: "7",
  8: "8",
  9: "9",
  "%": "percent",
};

document.addEventListener("keydown", (event) => {
  const mappedKey = keyboardMap[event.key];
  if (!mappedKey) {
    return;
  }

  event.preventDefault();
  processInput(mappedKey);
});

updateDisplay(currentValue);
