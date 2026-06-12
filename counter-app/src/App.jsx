import React, { useState } from "react";

function App() {
  // Counter State
  const [count, setCount] = useState(0);

  // Theme State
  const [isDarkMode, setIsDarkMode] = useState(false);

  // Increment Function
  const handleIncrement = () => {
    setCount(count + 1);
  };

  // Decrement Function
  const handleDecrement = () => {
    if (count > 0) {
      setCount(count - 1);
    }
  };

  // Reset Function
  const handleReset = () => {
    setCount(0);
  };

  // Toggle Theme Function
  const toggleTheme = () => {
    setIsDarkMode(!isDarkMode);
  };

  // Dynamic Styles
  const appStyle = {
    backgroundColor: isDarkMode ? "#121212" : "#ffffff",
    color: isDarkMode ? "#ffffff" : "#000000",
    height: "100vh",
    display: "flex",
    flexDirection: "column",
    justifyContent: "center",
    alignItems: "center",
    transition: "0.3s",
  };

  const buttonStyle = {
    padding: "10px 20px",
    margin: "10px",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    fontSize: "16px",
  };

  return (
    <div style={appStyle}>
      <h1>Digital Counter</h1>

      <h2 style={{ fontSize: "60px" }}>{count}</h2>

      <div>
        <button
          style={{ ...buttonStyle, backgroundColor: "#4CAF50", color: "white" }}
          onClick={handleIncrement}
        >
          Increment
        </button>

        <button
          style={{ ...buttonStyle, backgroundColor: "#f44336", color: "white" }}
          onClick={handleDecrement}
        >
          Decrement
        </button>
      </div>

      <button
        style={{ ...buttonStyle, backgroundColor: "#ff9800", color: "white" }}
        onClick={handleReset}
      >
        Reset
      </button>

      <button
        style={{ ...buttonStyle, backgroundColor: "#2196F3", color: "white" }}
        onClick={toggleTheme}
      >
        Toggle Theme
      </button>
    </div>
  );
}

export default App;