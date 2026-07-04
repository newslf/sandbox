// ============ MANTRA COPY ============
function copyMantra() {
  navigator.clipboard.writeText(mantraText).then(() => {
    const btn = document.getElementById('mantraCopyBtn');
    const text = document.getElementById('copyText');
    btn.classList.add('copied');
    text.textContent = '已复制到剪贴板';
    setTimeout(() => { btn.classList.remove('copied'); text.textContent = '一键复制全部口诀'; }, 2000);
  }).catch(() => {
    alert('复制失败，请手动复制');
  });
}
