(() => {
  'use strict';

  const rows = window.LIMEN_ATLAS || [];
  const text = document.getElementById('searchAtlas');
  const domain = document.getElementById('domainAtlas');
  const status = document.getElementById('statusAtlas');
  const list = document.getElementById('atlasList');
  const counter = document.getElementById('resultsCount');
  const domains = [...new Set(rows.map((row) => row.domain))].sort();

  for (const value of domains) {
    const option = document.createElement('option');
    option.value = value;
    option.textContent = value;
    domain.append(option);
  }

  function refresh() {
    const query = text.value.trim().toLowerCase();
    const selectedDomain = domain.value;
    const selectedStatus = status.value;
    const matches = rows.filter((row) => (
      (!selectedDomain || row.domain === selectedDomain)
      && (!selectedStatus || row.evidence_status === selectedStatus)
      && (!query || [row.name, row.domain, row.id].some((value) => value.toLowerCase().includes(query)))
    ));
    const checkedCount = rows.filter((row) => (
      row.evidence_status === 'abstract_checked' || row.evidence_status === 'full_text_checked'
    )).length;

    counter.textContent = `${matches.length} of ${rows.length} registered phenomena · ${checkedCount} have checked sources`;
    list.replaceChildren();
    for (const row of matches.slice(0, 200)) {
      const item = document.createElement('div');
      item.className = 'atlas-row';
      for (const value of [
        row.id,
        row.name,
        row.domain,
        row.evidence_status === 'full_text_checked'
          ? 'Full text checked'
          : row.evidence_status === 'abstract_checked' ? 'Source checked' : 'Review queue',
      ]) {
        const cell = document.createElement('span');
        cell.textContent = value;
        if (value === row.name) cell.className = 'topic';
        item.append(cell);
      }
      list.append(item);
    }
    if (matches.length === 0) {
      const empty = document.createElement('p');
      empty.textContent = 'No phenomenon has been registered under that description.';
      list.append(empty);
    }
  }

  [text, domain, status].forEach((element) => element.addEventListener('input', refresh));
  refresh();
})();
