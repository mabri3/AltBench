import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App";
// The starter Vite skeleton intentionally has no ambient CSS module declaration.
// @ts-ignore Vite resolves this stylesheet at build time.
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
