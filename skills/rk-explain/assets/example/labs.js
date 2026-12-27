{
  const $ = q => document.querySelector(q);
  const draw = () => {
    const rate = $('#rate').value / 100, tp = 0.9 * rate, fp = 0.2 * (1 - rate);
    const once = tp / (tp + fp), twice = 0.9 * tp / (0.9 * tp + 0.1 * fp);
    $('#rate-value').textContent = Math.round(rate * 100) + '%';
    $('#rate-bars').innerHTML = [['Quick test', once, ''], ['Two steps', twice, ' alt']].map(([name, value, cls]) =>
      `<div class="bar${cls}"><span>${name}</span><div><i style="width:${value * 100}%"></i></div><output>${value.toFixed(2)}</output></div>`).join('');
    $('#rate-text').textContent = `Precision rises from ${once.toFixed(2)} to ${twice.toFixed(2)}.`;
  };
  $('#rate').oninput = draw;
  draw();
}
