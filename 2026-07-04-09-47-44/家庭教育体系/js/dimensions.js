// ============ DIMENSION TABS ============
const dimTabs = document.querySelectorAll('.dim-tab');
const dimPanels = document.querySelectorAll('.dim-panel');
let viewedDims = new Set(['money']);

dimTabs.forEach(tab => {
  tab.addEventListener('click', () => {
    const dim = tab.dataset.dim;
    dimTabs.forEach(t => t.classList.remove('active'));
    tab.classList.add('active');
    tab.setAttribute('aria-selected','true');
    dimPanels.forEach(p => p.classList.remove('active'));
    document.querySelector(`.dim-panel[data-dim="${dim}"]`).classList.add('active');
    viewedDims.add(dim);
    updateDimProgress();
  });
  tab.addEventListener('keydown', (e) => {
    const tabs = Array.from(dimTabs);
    const idx = tabs.indexOf(tab);
    if (e.key === 'ArrowRight' && idx < tabs.length-1) { tabs[idx+1].focus(); tabs[idx+1].click(); }
    if (e.key === 'ArrowLeft' && idx > 0) { tabs[idx-1].focus(); tabs[idx-1].click(); }
  });
});

function updateDimProgress() {
  const count = viewedDims.size;
  document.getElementById('dimCount').textContent = count;
  document.getElementById('dimProgressFill').style.width = (count / 5 * 100) + '%';
}
