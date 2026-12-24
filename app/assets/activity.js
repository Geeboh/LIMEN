(() => {
  const wall = document.querySelector('.wall');
  const notices = [...wall.querySelectorAll('.entry:not(.entry--filed)')];
  const back = document.querySelector('#step-back');
  const status = document.querySelector('#board-status');
  const bridge = document.querySelector('#grey-bridge');
  let selected = null;
  const stepBack = () => {
    if (!selected) return;
    const prior = selected;
    selected.classList.remove('is-selected');
    wall.classList.remove('is-close', 'is-bridged');
    document.body.classList.remove('board-close');
    bridge.setAttribute('aria-pressed', 'false');
    selectedPrint.disabled = true;
    selected = null;
    back.hidden = true;
    status.textContent = 'Choose a paper to step closer.';
    prior.focus();
  };
  let select = paper => {
    if (selected === paper) return stepBack();
    selected?.classList.remove('is-selected');
    selected = paper;
    paper.classList.add('is-selected');
    wall.classList.add('is-close');
    document.body.classList.add('board-close');
    back.hidden = false;
    status.textContent = `${paper.querySelector('h2').textContent}. Press Escape or Step back to see the whole board.`;
    back.focus();
  };
  notices.forEach((paper, index) => {
    paper.tabIndex = 0;
    paper.setAttribute('role', 'group');
    paper.setAttribute('aria-label', `Notice: ${paper.querySelector('h2').textContent}. Press Enter or Space to read closer.`);
    paper.addEventListener('click', event => {
      if (event.target.closest('a')) return;
      select(paper);
    });
    paper.addEventListener('keydown', event => {
      if (event.target !== paper) return;
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault(); select(paper);
      } else if (event.key === 'ArrowRight' || event.key === 'ArrowDown') {
        event.preventDefault(); notices[(index + 1) % notices.length].focus();
      } else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') {
        event.preventDefault(); notices[(index + notices.length - 1) % notices.length].focus();
      }
    });
  });
  back.addEventListener('click', stepBack);
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && selected) return stepBack();
    if (!selected || document.querySelector('dialog[open]')) return;
    if (event.key === 'ArrowRight' || event.key === 'ArrowDown' || event.key === 'ArrowLeft' || event.key === 'ArrowUp') {
      const index = notices.indexOf(selected);
      const next = event.key === 'ArrowRight' || event.key === 'ArrowDown' ? index + 1 : index - 1;
      event.preventDefault();
      select(notices[(next + notices.length) % notices.length]);
    }
  });
  bridge.addEventListener('click', () => {
    const on = bridge.getAttribute('aria-pressed') !== 'true';
    bridge.setAttribute('aria-pressed', String(on));
    wall.classList.toggle('is-bridged', on);
  });
  const dialog = document.querySelector('#large-print-dialog');
  const content = document.querySelector('#print-content');
  const largePrint = document.querySelector('#large-print');
  const selectedPrint = document.querySelector('#large-print-selected');
  const closePrint = document.querySelector('#close-print');
  let printReturnFocus = largePrint;
  selectedPrint.disabled = true;
  selectedPrint.hidden = true;
  const openPrint = papers => {
    content.replaceChildren(...papers.map(entry => {
      const clone = entry.cloneNode(true);
      clone.removeAttribute('tabindex');
      clone.classList.remove('is-selected');
      return clone;
    }));
    printReturnFocus = document.activeElement;
    dialog.showModal();
    closePrint.focus();
  };
  largePrint.addEventListener('click', () => openPrint([...wall.querySelectorAll('.entry')]));
  selectedPrint.addEventListener('click', () => selected && openPrint([selected]));
  closePrint.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => printReturnFocus.focus());
  const priorSelect = select;
  select = paper => {
    priorSelect(paper);
    selectedPrint.disabled = !selected;
    selectedPrint.hidden = !selected;
  };
  largePrint.hidden = false;
  bridge.hidden = false;
  status.textContent = 'Choose a paper to step closer. Use Escape or Step back to return.';
  document.querySelector('.board-intro').textContent = 'Staff notices · Choose a paper to step closer. Full text remains available below.';
})();
