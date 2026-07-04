// ============ GAME THEORY ANIMATION ============
const gamePaths = {
  persist: { nodes: ['p-node1','p-node2','p-node3'], label: 'p-label', color: 'var(--success)', marker: 'url(#arrGreen)' },
  yield: { nodes: ['y-node1','y-node2','y-node3'], label: 'y-label', color: 'var(--danger)', marker: 'url(#arrRed)' }
};
let gameAnimating = false;

function animateGamePath(type) {
  if (gameAnimating) return;
  gameAnimating = true;
  const path = gamePaths[type];
  resetGamePath(true);

  path.nodes.forEach((nodeId, i) => {
    setTimeout(() => {
      const node = document.getElementById(nodeId);
      const label = document.getElementById(path.label);
      node.setAttribute('fill', path.color);
      node.setAttribute('stroke', path.color);
      node.setAttribute('stroke-dasharray', '0');
      node.classList.add('active');
      setTimeout(() => node.classList.remove('active'), 500);
      if (i > 0) {
        const from = document.getElementById(path.nodes[i-1]);
        const line = findLineBetween(from, node);
        if (line) { line.setAttribute('stroke', path.color); line.setAttribute('marker-end', path.marker); }
      }
      if (i === path.nodes.length - 1) {
        label.setAttribute('opacity', '1');
        gameAnimating = false;
      }
    }, i * 400);
  });
}
function findLineBetween(from, to) {
  const lines = document.querySelectorAll('#gameSvg line');
  const fromX = from.x.baseVal.value + from.width.baseVal.value;
  const toX = to.x.baseVal.value;
  for (const line of lines) {
    if (Math.abs(line.x1.baseVal.value - fromX) < 5 && Math.abs(line.x2.baseVal.value - toX) < 5) return line;
  }
  return null;
}
function resetGamePath(silent) {
  gameAnimating = silent ? gameAnimating : false;
  if (!silent) gameAnimating = false;
  Object.values(gamePaths).forEach(path => {
    path.nodes.forEach(nodeId => {
      const node = document.getElementById(nodeId);
      node.setAttribute('fill', 'var(--card-bg)');
      node.setAttribute('stroke', 'var(--border)');
      node.setAttribute('stroke-dasharray', '5,3');
    });
    const label = document.getElementById(path.label);
    label.setAttribute('opacity', '0.3');
    document.querySelectorAll('#gameSvg line').forEach(line => {
      line.setAttribute('stroke', 'var(--border)');
      line.setAttribute('marker-end', 'url(#arrGray)');
    });
  });
}
