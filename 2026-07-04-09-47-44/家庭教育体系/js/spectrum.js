// ============ COMPANIONSHIP SPECTRUM ============
const spectrumBars = document.querySelectorAll('.spectrum-bar');
const specTitle = document.getElementById('specTitle');
const specDesc = document.getElementById('specDesc');
const spectrumTooltip = document.getElementById('spectrumTooltip');

spectrumBars.forEach(bar => {
  bar.addEventListener('click', () => {
    const idx = parseInt(bar.dataset.idx);
    specTitle.textContent = spectrumData[idx].level;
    specDesc.textContent = spectrumData[idx].nature;
    spectrumTooltip.classList.add('visible');
  });
  bar.addEventListener('mouseenter', () => {
    const idx = parseInt(bar.dataset.idx);
    specTitle.textContent = spectrumData[idx].level;
    specDesc.textContent = spectrumData[idx].nature;
    spectrumTooltip.classList.add('visible');
  });
});
