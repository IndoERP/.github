(() => {
  const demo = document.querySelector('#assistant');
  const questions = demo.querySelectorAll('.a-questions button');
  const reports = demo.querySelectorAll('.a-report');
  for (const question of questions) {
    question.disabled = false;
    question.addEventListener('click', () => {
      questions.forEach(item => item.setAttribute('aria-pressed', String(item === question)));
      reports.forEach(report => { report.hidden = report.id !== question.getAttribute('aria-controls'); });
    });
  }
  for (const report of reports) {
    const buttons = report.querySelectorAll('[data-plot]');
    for (const button of buttons) {
      button.addEventListener('click', () => {
        report.dataset.mode = button.dataset.plot;
        buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      });
    }
  }
  demo.classList.add('a-ready');
})();
