let currentSimId = null;
let intervalId = null;
const canvas = document.getElementById('tablero');
const ctx = canvas.getContext('2d');

async function obtenerClima() {
    const ciudad = document.getElementById('ciudad').value;
    const response = await fetch(`/api/weather/?city=${ciudad}`);
    const data = await response.json();
    document.getElementById('p').value = data.p;
    document.getElementById('f').value = data.f;
}

async function crearSimulacion() {
    const s = document.getElementById('size').value;
    const p = document.getElementById('p').value;
    const f = document.getElementById('f').value;

    const response = await fetch('/api/simulations/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ size: parseInt(s), p: parseFloat(p), f: parseFloat(f) })
    });

    const data = await response.json();
    currentSimId = data.id;
    document.getElementById('sim-id').innerText = currentSimId;
    dibujar(data.grid, s);
    actualizarStats(data);
}

async function avanzarPaso() {
    if (!currentSimId) return;

    const response = await fetch(`/api/simulations/${currentSimId}/step/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ steps: 1 })
    });

    const data = await response.json();
    dibujar(data.grid, data.grid.length);
    actualizarStats(data);
}

function dibujar(grid, size) {
    const cellSize = 400 / size;
    canvas.width = 400;
    canvas.height = 400;

    for (let y = 0; y < size; y++) {
        for (let x = 0; x < size; x++) {
            const valor = grid[y][x];
            if (valor === 1) ctx.fillStyle = 'green';
            else if (valor === 2) ctx.fillStyle = 'orange';
            else ctx.fillStyle = 'black';
            ctx.fillRect(x * cellSize, y * cellSize, cellSize, cellSize);
        }
    }
}

function actualizarStats(data) {
    document.getElementById('sim-pasos').innerText = data.steps_count;
    document.getElementById('sim-densidad').innerText = data.tree_density;
    document.getElementById('sim-hist').innerText = JSON.stringify(data.fire_history);
}

function alternarAuto() {
    if (intervalId) {
        clearInterval(intervalId);
        intervalId = null;
    } else {
        intervalId = setInterval(avanzarPaso, 200);
    }
}

async function borrarSimulacion() {
    if (!currentSimId) return;
    await fetch(`/api/simulations/${currentSimId}/`, { method: 'DELETE' });
    currentSimId = null;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
}

