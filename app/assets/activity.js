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

  status.textContent = `${feed.entries.length} commits reachable from HEAD ${feed.head}. This is a snapshot, not a live event stream.`;
  for (const entry of feed.entries) {
    const article = document.createElement('article');
    article.className = 'entry';
    const heading = document.createElement('h2');
    heading.textContent = entry.subject;
    article.append(heading);

    const details = document.createElement('p');
    details.className = 'meta';
    details.textContent = `${entry.sha} · ${entry.classification} · Rules: ${entry.ruleIds.join(', ')}`;
    article.append(details);

    if (entry.classificationOverride) {
      const override = document.createElement('p');
      override.className = 'override';
      override.textContent = `Commit footer requests ${entry.classificationOverride.requestedClassification} instead of ${entry.classificationOverride.defaultClassification}. Reason: ${entry.classificationOverride.reason}`;
      article.append(override);
    }

    if (entry.parents.length) {
      const parents = document.createElement('p');
      parents.className = 'parents';
      parents.textContent = `Parents: ${entry.parents.join(', ')}`;
      article.append(parents);
    }

    const paths = document.createElement('ul');
    paths.className = 'paths';
    for (const path of entry.paths) {
      const item = document.createElement('li');
      item.textContent = path;
      paths.append(item);
    }
    article.append(paths);

    const message = document.createElement('p');
    message.className = 'message';
    message.textContent = entry.message;
    article.append(message);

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
