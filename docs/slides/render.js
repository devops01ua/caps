R.flow = graphSlide('flow', {
  you: [0, 139, 160, 62, 'You', 'audience + goal'],
  ask: [210, 139, 180, 62, 'Intake', 'what Claude asks'],
  rec: [450, 40, 210, 62, 'Slides', 'recipe + story'],
  eng: [450, 238, 210, 62, 'Diagrams', 'engines + icons'],
  chk: [720, 139, 200, 62, 'check_deck.sh', 'every slide'],
  html: [980, 60, 172, 62, 'deck.html', 'one file'],
  pdf: [980, 218, 172, 62, 'deck.pdf', 'page per slide']
}, ['you>ask', 'ask>rec', 'ask>eng', 'rec>chk', 'eng>chk', 'chk>html', 'chk>pdf'], [
  { k: 'Ask', on: 'you ask', f: 'you>ask', m: 'You say who the deck is for and <b>the one thing they should do after it</b>.' },
  { k: 'Intake', on: 'you ask rec eng', e: 'you>ask', f: 'ask>rec ask>eng', hi: 'ask', m: 'Claude asks the rest: live or <b>read alone</b>, language, how much internal detail.' },
  { k: 'Check', on: 'you ask rec eng chk', e: 'you>ask ask>rec ask>eng', f: 'rec>chk eng>chk', warn: 'chk', m: 'A script screenshots <b>the last step of every slide</b>; overlaps get fixed before anyone sees them.' },
  { k: 'Ship', on: '*', e: 'you>ask ask>rec ask>eng rec>chk eng>chk', f: 'chk>html chk>pdf', ok: 'html pdf', m: 'One HTML file to share by link, and <b>a PDF</b> for people who cannot open it.' }
]);
R.term = termSlide('term', [
  { k: 'Icons', lines: __ICONS__,
    m: '<code>icons.py</code> turns the official AWS icon files into <b>one map inlined in the deck</b>, and refuses SVGs with scripts.' },
  { k: 'Check', clear: true, lines: __DECK__,
    m: '<code>check_deck.sh</code> takes <b>a screenshot of the last step of every slide</b> and prints the PDF.' },
  { k: 'Counter', hl: true, lines: [],
    m: 'The counter is read from the page, so <b>"step 4/4" proves the screenshot shows the last step</b>.' }
]);
R.ctl = k => narrate('ctl', ['On screen', 'Elsewhere'][k], [
  'Keyboard, click and swipe, <b>notes for reading alone</b>, full screen.',
  'For paper and calm screens: <b>a PDF</b>, reduced motion, and nothing to install.'][k]);
