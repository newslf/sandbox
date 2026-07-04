// ============ CHECKLIST ============
function getTodayKey() { return new Date().toISOString().split('T')[0]; }
function loadChecklist() {
  const key = getTodayKey();
  const saved = JSON.parse(localStorage.getItem('checklist_' + key) || 'null');
  if (saved) {
    saved.forEach((checked, i) => {
      if (checked) {
        const item = document.querySelector(`.checklist-item[data-idx="${i}"]`);
        if (item) item.classList.add('checked');
      }
    });
    if (saved.every(v => v)) showCelebration();
  }
  updateHistory();
  updateStreak();
}
function saveChecklist() {
  const key = getTodayKey();
  const items = [];
  document.querySelectorAll('.checklist-item').forEach(el => {
    items.push(el.classList.contains('checked'));
  });
  localStorage.setItem('checklist_' + key, JSON.stringify(items));
  updateHistory();
  updateStreak();
}
function toggleCheck(el) {
  el.classList.toggle('checked');
  saveChecklist();
  const allChecked = Array.from(document.querySelectorAll('.checklist-item')).every(item => item.classList.contains('checked'));
  if (allChecked) showCelebration();
  else document.getElementById('celebration').classList.remove('show');
}
function showCelebration() {
  document.getElementById('celebration').classList.add('show');
  // Confetti
  const emojis = ['🎉','✨','🌟','💪','❤️'];
  for (let i = 0; i < 15; i++) {
    setTimeout(() => {
      const confetti = document.createElement('div');
      confetti.className = 'confetti';
      confetti.textContent = emojis[Math.floor(Math.random() * emojis.length)];
      confetti.style.left = Math.random() * 100 + '%';
      confetti.style.top = '-20px';
      confetti.style.animationDuration = (1.5 + Math.random() * 2) + 's';
      document.body.appendChild(confetti);
      setTimeout(() => confetti.remove(), 3000);
    }, i * 80);
  }
}
function updateHistory() {
  const dots = document.getElementById('historyDots');
  dots.innerHTML = '';
  for (let i = 6; i >= 0; i--) {
    const d = new Date();
    d.setDate(d.getDate() - i);
    const key = d.toISOString().split('T')[0];
    const saved = JSON.parse(localStorage.getItem('checklist_' + key) || 'null');
    const done = saved && saved.every(v => v);
    const dot = document.createElement('div');
    dot.className = 'checklist-dot' + (done ? ' done' : '');
    dot.title = key;
    dots.appendChild(dot);
  }
}
function updateStreak() {
  let streak = 0;
  for (let i = 0; i < 365; i++) {
    const d = new Date();
    d.setDate(d.getDate() - i);
    const key = d.toISOString().split('T')[0];
    const saved = JSON.parse(localStorage.getItem('checklist_' + key) || 'null');
    if (saved && saved.every(v => v)) streak++;
    else break;
  }
  document.getElementById('streakCount').textContent = streak;
}
function resetChecklist() {
  document.getElementById('resetModal').classList.add('show');
}
function closeModal() {
  document.getElementById('resetModal').classList.remove('show');
}
function confirmReset() {
  document.querySelectorAll('.checklist-item').forEach(el => el.classList.remove('checked'));
  document.getElementById('celebration').classList.remove('show');
  localStorage.removeItem('checklist_' + getTodayKey());
  closeModal();
  updateHistory();
  updateStreak();
}
document.getElementById('resetModal').addEventListener('click', (e) => {
  if (e.target === e.currentTarget) closeModal();
});
