R.flow = graphSlide('flow', {
  you: [0, 139, 160, 62, 'You', 'audience + goal'],
  ask: [210, 139, 180, 62, 'Intake', 'what Claude asks'],
  rec: [450, 40, 210, 62, 'Slides', 'recipe + story'],
  eng: [450, 238, 210, 62, 'Diagrams', 'engines + icons'],
  chk: [720, 139, 200, 62, 'check_deck.sh', 'every step'],
  html: [980, 60, 172, 62, 'deck.html', 'shared by link'],
  pdf: [980, 218, 172, 62, 'deck.pdf', 'page per slide']
}, ['you>ask', 'ask>rec', 'ask>eng', 'rec>chk', 'eng>chk', 'chk>html', 'chk>pdf'], [
  { k: 'Ask', on: 'you ask', f: 'you>ask', m: 'You say who the deck is for and <b>the one thing they should do after it</b>.' },
  { k: 'Intake', on: 'you ask rec eng', e: 'you>ask', f: 'ask>rec ask>eng', hi: 'ask', m: 'Claude asks the rest: live or <b>read alone</b>, language, how much internal detail.' },
  { k: 'Check', on: 'you ask rec eng chk', e: 'you>ask ask>rec ask>eng', f: 'rec>chk eng>chk', warn: 'chk', m: 'A script captures <b>every step of every slide</b>.<br>Overlaps get fixed before anyone sees them.' },
  { k: 'Ship', on: '*', e: 'you>ask ask>rec ask>eng rec>chk eng>chk', f: 'chk>html chk>pdf', ok: 'html pdf', m: 'One HTML file to share by link, and <b>a PDF</b> for people who cannot open it.' },
  { k: 'Where it breaks', on: '*', e: 'you>ask ask>rec ask>eng chk>pdf', fb: 'rec>chk eng>chk chk>html', bad: 'rec chk html', dim: 'pdf', m: 'A claim nobody checked, a step nobody looked at, a page <b>more people can open than you think</b>.<br>The next slide shows the rules for them.' }
]);
R.rules = (() => {
  const N = ['An id on its own', 'A claim about access', 'Two thoughts in one line', 'A page you think is private', 'A reused class name'];
  const D = [
    ['<b>TICKET-123</b><span>overdue</span>', '<b>Alert on lost log lines</b><span>TICKET-123, overdue, no owner</span>',
      'Plain words come first, then <b>the id with its status and owner</b>.<br>Nobody has to open the tracker to follow the slide.'],
    ['<b>Only the platform team can merge</b><span>taken from the design</span>', '<b>Planned: only the platform team merges</b><span>Today developers can merge too, checked in the live settings</span>',
      'A statement about access is <b>read from the live system</b> before it goes on a slide.<br>If it is only the plan, the slide says so.'],
    ['<span>The queue filled up at 02:10; the alert fired forty minutes later, and by then two partners had called.</span>', '<span>The queue filled up at 02:10.</span><span><b>The alert fired 40 minutes later.</b></span><span>By then two partners had called.</span>',
      'Each thought <b>starts on a new line</b>.<br>The audience reads it at a glance and goes back to the speaker.'],
    ['<b>Created private</b><span>so update it and move on</span>', '<b>Sharing: anyone with the link</b><span>Say what the page shows, then update it</span>',
      'Its owner may have shared the page since, so <b>who can open it is read before every update</b>.<br>Internal names on it are listed first.'],
    ['<div class="dm-clash"><span>"orderId": "keyword"</span><span>"userId": "keyword"</span></div><span>.g also belongs to the graph engine</span>', '<div class="dm-mono"><span>"orderId": "keyword"</span><span>"userId": "keyword"</span></div><span>.dm-code, a prefix of its own</span>',
      'A class name the engines already use <b>breaks the layout without an error</b>.<br>Custom classes get a prefix of their own.']];
  return k => {
    $('#rules-box').innerHTML = '<div class="dm-names">' + N.map((n, i) => `<div class="${i === k ? 'dm-now' : i < k ? 'dm-past' : ''}"><i>${i + 1}</i>${n}</div>`).join('') + '</div>' +
      `<div class="dm-card dm-before"><em>First draft</em>${D[k][0]}</div><div class="dm-arrow">→</div><div class="dm-card dm-after"><em>After the rule</em>${D[k][1]}</div>`;
    narrate('rules', N[k], D[k][2]);
  };
})();
R.kinds = (() => {
  const T = [
    ['Review', 'look back at a month', ['Question, answer, agenda', 'Map with the breaks', 'What happened', 'Numbers against last period', 'Decisions with owners']],
    ['Design', 'agree a new process', ['Today, on one real change', 'The target', 'One request through it', 'Who may do what', 'Left out, plan, actions']],
    ['Agreement', 'sign off a list or a rule', ['Where it sits', 'How it decides', 'Exceptions so far', 'Fresh data', 'State by owner, actions']]];
  const S = [
    ['First two slides', 'Every deck opens with <b>the question and a map of the system</b>.<br>After that each kind of meeting has its own order.'],
    ['Review', 'Someone who joins cold needs <b>the map before the numbers</b>.<br>Each break on the map gets its own slide.'],
    ['Design', 'It follows one real change through the old way and the new way.<br>The slides mark <b>what is only designed and what already works</b>.'],
    ['Agreement', 'Real requests show the rule at work: one passes, others fail.<br><b>Every status in the source list</b> is on the slide.']];
  return k => {
    $('#kinds-box').innerHTML = T.map(([n, w, c], i) => `<div class="dm-row ${k === 0 || i === k - 1 ? '' : 'dm-off'}"><div class="dm-kind"><b>${n}</b><span>${w}</span></div>` +
      c.map((x, j) => `<div class="dm-chip ${i === k - 1 ? 'dm-hot' : ''}">${x}</div>`).join('') + '</div>').join('');
    narrate('kinds', S[k][0], S[k][1]);
  };
})();
R.term = termSlide('term', [
  { k: 'Icons', lines: __ICONS__,
    m: '<code>icons.py</code> turns the official AWS icon files into <b>one map inlined in the deck</b>.<br>It refuses SVGs with scripts.' },
  { k: 'Last steps', clear: true, lines: __DECK__,
    m: '<code>check_deck.sh</code> captures <b>the last step of every slide</b> and prints the PDF.' },
  { k: 'Counter', hl: true, lines: [],
    m: 'The counter is read from the page.<br>So <b>"step 5/5" proves the screenshot shows the last step</b>.' },
  { k: 'Every step', clear: true, lines: __ALL__,
    m: 'With <code>all</code> it captures <b>every step</b> and lists text that leaves its box or is under 15px.<br>Overlaps often sit in the middle steps.' }
]);
R.ctl = k => narrate('ctl', ['On screen', 'Elsewhere'][k], [
  'Keyboard, click and swipe, <b>notes for reading alone</b>, full screen.',
  'For paper there is <b>a PDF</b>, for calm screens reduced motion.<br>There is nothing to install.'][k]);
