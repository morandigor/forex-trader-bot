import { spawn } from "child_process";

console.log("Starting Python app...");

const pythonProcess = spawn("python3", ["-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "5000"], {
  stdio: "inherit",
});

pythonProcess.on("close", (code) => {
  console.log(`Python process exited with code ${code}`);
  process.exit(code ?? 0);
});

// Handle termination signals
process.on("SIGTERM", () => {
  pythonProcess.kill("SIGTERM");
});

process.on("SIGINT", () => {
  pythonProcess.kill("SIGINT");
});
