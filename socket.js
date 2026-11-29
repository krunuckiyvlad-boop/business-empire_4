// Спільне підключення до сервера для всіх сторінок.
(function () {
  const statusEl = document.getElementById("connection-status");

  function setStatus(text, cls) {
    if (!statusEl) return;
    statusEl.textContent = text;
    statusEl.className = "status " + (cls || "");
  }

  const socket = io({ transports: ["websocket", "polling"] });

  socket.on("server_hello", () => setStatus("Онлайн", "online"));
  socket.on("disconnect", () => setStatus("Немає зв'язку, підключаюся знову…", "offline"));
  socket.on("connect_error", () => setStatus("Сервер прокидається, зачекай…", "offline"));

  window.BE = window.BE || {};
  window.BE.socket = socket;
})();
