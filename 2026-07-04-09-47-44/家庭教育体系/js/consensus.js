// ============ CONSENSUS TOGGLES ============
function loadConsensusState() {
  let count = 0;
  document.querySelectorAll('.consensus-card').forEach(card => {
    const ccId = card.dataset.cc;
    const agreed = localStorage.getItem('consensus_' + ccId) === 'true';
    if (agreed) {
      card.classList.add('agreed');
      card.querySelector('.toggle-switch').classList.add('on');
      count++;
    }
  });
  updateConsensusCount(count);
}
function toggleConsensus(ccId, el) {
  const card = el.closest('.consensus-card');
  const isOn = el.classList.contains('on');
  el.classList.toggle('on');
  card.classList.toggle('agreed');
  localStorage.setItem('consensus_' + ccId, !isOn);
  const total = document.querySelectorAll('.consensus-card.agreed').length;
  updateConsensusCount(total);
}
function updateConsensusCount(count) {
  document.getElementById('consensusCount').textContent = count;
  if (count === 6) {
    document.getElementById('consensusProgress').innerHTML = '<strong style="color:var(--success)">🎉 夫妻完全同频！</strong>';
  }
}
loadConsensusState();
