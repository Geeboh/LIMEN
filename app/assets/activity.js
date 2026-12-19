(() => {
  'use strict';

  const status = document.getElementById('feedStatus');
  const list = document.getElementById('activity');
  const feed = window.LIMEN_ACTIVITY;
  if (!feed || !Array.isArray(feed.entries)) return;
  const voiceLabels = {
    research: 'LIMEN Research',
    reassurance: 'Department of Public Reassurance',
    janitor: 'Janitor',
  };

  status.textContent = `${feed.entries.length} notices in the current activity register.`;
  for (const entry of feed.entries) {
    const article = document.createElement('article');
    article.className = 'entry';
    const heading = document.createElement('h2');
    heading.textContent = entry.title;
    article.append(heading);


    if (entry.records.length) {
      const records = document.createElement('div');
      records.className = 'records';
      for (const record of entry.records) {
        const link = document.createElement('a');
        link.href = record.href;
        link.textContent = record.id;
        records.append(link);
      }
      article.append(records);
    }

    const reactions = document.createElement('div');
    reactions.className = 'reactions';
    for (const reaction of entry.reactions) {
      const card = document.createElement('section');
      card.className = 'reaction';
      const voice = document.createElement('h3');
      voice.textContent = voiceLabels[reaction.voice];
      const text = document.createElement('p');
      text.textContent = reaction.text;
      card.append(voice, text);
      reactions.append(card);
    }
    article.append(reactions);
    list.append(article);
  }
})();
