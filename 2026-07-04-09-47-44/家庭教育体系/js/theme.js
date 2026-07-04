// ============ THEME ============
function initTheme() {
  const saved = localStorage.getItem('parenting-theme');
  const prefersDark = window.matchMedia('(prefers-color-scheme:dark)').matches;
  const theme = saved || (prefersDark ? 'dark' : 'light');
  applyTheme(theme);
}
function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  document.getElementById('themeToggle').textContent = theme === 'dark' ? '🌙' : '☀️';
  localStorage.setItem('parenting-theme', theme);
}
document.getElementById('themeToggle').addEventListener('click', () => {
  const current = document.documentElement.getAttribute('data-theme');
  applyTheme(current === 'dark' ? 'light' : 'dark');
});
window.matchMedia('(prefers-color-scheme:dark)').addEventListener('change', (e) => {
  if (!localStorage.getItem('parenting-theme')) applyTheme(e.matches ? 'dark' : 'light');
});
initTheme();
