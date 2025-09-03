
(function(){
  // Intenta cargar la librería real si está disponible. Si no, el placeholder no romperá la UI.
  var socket;
  try {
    socket = io({ path: "/socket.io" , transports: ["websocket", "polling"] });
  } catch (e) {
    console.warn("Socket.IO real no disponible, usando mock.");
    socket = { on: function(){}, emit:function(){} };
  }

  const ns = "/stream";
  if (socket && socket.io) {
    socket.on("connect", function(){
      console.log("Conectado a Socket.IO:", socket.id);
    });
  }

  const currentEl = document.getElementById("current-reading");
  const metaEl = document.getElementById("current-meta");
  const lastJsonEl = document.getElementById("last-json");

  const ctx = document.getElementById("realtimeChart");
  let dataPoints = [];
  let labels = [];

  let chart;
  function ensureChart(){
    if (typeof Chart === "undefined" || !ctx) return;
    if (chart) return chart;
    chart = new Chart(ctx, {
      type: "line",
      data: {
        labels: labels,
        datasets: [{
          label: "Sensor value",
          data: dataPoints,
          borderWidth: 2,
          tension: 0.25
        }]
      },
      options: {
        animation: false,
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { ticks: { color: "#9fb0d9" } },
          y: { ticks: { color: "#9fb0d9" } }
        },
        plugins: { legend: { labels: { color: "#e6ebff" } } }
      }
    });
    return chart;
  }
  ensureChart();

  function addPoint(value){
    const ts = new Date().toLocaleTimeString();
    labels.push(ts);
    dataPoints.push(value);
    if (labels.length > 50){ labels.shift(); dataPoints.shift(); }
    if (chart){ chart.update(); }
  }

  function setCurrent(value, unit, device, metric){
    currentEl.textContent = `${value}${unit ? " " + unit : ""}`;
    metaEl.textContent = `${device || "device"} · ${metric || "metric"}`;
  }

  function handleData(d){
    try { lastJsonEl.textContent = JSON.stringify(d, null, 2); } catch(e){}
    const value = Number(d.value ?? d.reading ?? d.v ?? 0);
    const unit = d.unit ?? "";
    setCurrent(value, unit, d.device, d.metric);
    addPoint(value);
  }

  // Suscripción al namespace
  if (socket && socket.on) {
    socket.on("sensor_data", handleData);
  }

  // Fallback: probar endpoint HTTP cada 5s (solo para demo si no hay Socket.IO real)
  setInterval(function(){
    if (!chart) ensureChart();
  }, 5000);

})();
