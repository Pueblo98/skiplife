/* ===== SkipLife.ai — Main Script ===== */

// ── DOM References ──────────────────────────────────────────────
const progressContainer = document.getElementById('progress-bar-container');
const progressFill      = document.getElementById('progressFill');
const progressNum       = document.getElementById('progressNum');
const featuresSection   = document.getElementById('features');
const revealSection     = document.getElementById('reveal');
const messageSection    = document.getElementById('message');
const startBtn          = document.getElementById('startBtn');
const continueBtn       = document.getElementById('continueBtn');
const shareBtn          = document.getElementById('shareBtn');
const toast             = document.getElementById('toast');

// ── CTA Button: Smooth scroll to features ───────────────────────
startBtn.addEventListener('click', () => {
  featuresSection.scrollIntoView({ behavior: 'smooth' });
});

// ── Intersection Observer: Card entrance animations ─────────────
const cardObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        // Stagger cards slightly
        setTimeout(() => {
          entry.target.classList.add('visible');
        }, (i % 3) * 120);
        cardObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.15, rootMargin: '0px 0px -50px 0px' }
);

document.querySelectorAll('.feature-card').forEach(card => {
  cardObserver.observe(card);
});

// ── Scroll-driven progress counter ──────────────────────────────
let revealTriggered = false;
let revealAnimating = false;

function getScrollProgress() {
  const featuresTop    = featuresSection.offsetTop;
  const featuresHeight = featuresSection.offsetHeight;
  const scrollY        = window.scrollY;
  const viewportH      = window.innerHeight;

  // Start counting when features section enters view, finish when user reaches bottom
  const start = featuresTop - viewportH * 0.3;
  const end   = featuresTop + featuresHeight - viewportH * 0.5;
  const raw   = (scrollY - start) / (end - start);

  return Math.min(Math.max(raw, 0), 1);
}

function onScroll() {
  const scrollY    = window.scrollY;
  const featuresTop = featuresSection.offsetTop;

  // Show / hide sticky progress bar
  if (scrollY > featuresTop - 100) {
    progressContainer.classList.add('visible');
  } else {
    progressContainer.classList.remove('visible');
  }

  // Hide progress bar once we're deep into reveal / message
  const revealTop = revealSection.offsetTop;
  if (scrollY > revealTop + window.innerHeight * 0.5) {
    progressContainer.classList.remove('visible');
  }

  // Update progress counter
  const progress = getScrollProgress();
  const pct      = Math.round(progress * 100);

  progressFill.style.width = pct + '%';
  progressNum.textContent  = pct + '%';

  // Style shift when alarming (>= 75%)
  if (pct >= 75) {
    progressNum.classList.add('alarming');
    progressFill.classList.add('alarming');
  } else {
    progressNum.classList.remove('alarming');
    progressFill.classList.remove('alarming');
  }

  // Trigger reveal at 100%
  if (pct >= 100 && !revealTriggered) {
    revealTriggered = true;
    triggerReveal();
  }
}

window.addEventListener('scroll', onScroll, { passive: true });

// ── Reveal Sequence ──────────────────────────────────────────────
const REVEAL_LINES = [
  { id: 'rl-0', delay: 400 },
  { id: 'rl-1', delay: 1200 },
  { id: 'rl-2', delay: 2400 },
  { id: 'rl-3', delay: 3400 },
  { id: 'rl-4', delay: 4400 },
  { id: 'rl-5', delay: 5400 },
  { id: 'rl-6', delay: 7000 },
  { id: 'rl-7', delay: 9200 },
  { id: 'revealContinue', delay: 11000 },
];

function triggerReveal() {
  if (revealAnimating) return;
  revealAnimating = true;

  // Scroll to reveal section
  setTimeout(() => {
    revealSection.scrollIntoView({ behavior: 'smooth' });
  }, 200);

  // Fade reveal section in
  setTimeout(() => {
    revealSection.classList.add('active');
  }, 600);

  // Sequence each line
  REVEAL_LINES.forEach(({ id, delay }) => {
    setTimeout(() => {
      const el = document.getElementById(id);
      if (el) el.classList.add('visible');
    }, delay);
  });
}

// ── Continue Button: Scroll to message ──────────────────────────
continueBtn.addEventListener('click', () => {
  messageSection.scrollIntoView({ behavior: 'smooth' });
});

// ── Share Button: Copy URL to clipboard + toast ──────────────────
shareBtn.addEventListener('click', () => {
  const url = window.location.href;

  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(url).then(() => showToast());
  } else {
    // Fallback for browsers without clipboard API
    const ta = document.createElement('textarea');
    ta.value = url;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
    showToast();
  }
});

function showToast() {
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 3000);
}

// ── Initial check (in case page loads mid-scroll) ────────────────
onScroll();


/* ================================================================
   LIFE SIMULATOR GAME
   ================================================================ */

// ── Scenario Data ────────────────────────────────────────────────
const SCENARIOS = [
  {
    emoji: '⏰',
    situation: "It's Monday. Your alarm goes off at 7am. You're exhausted, your bed is warm, and the day ahead feels overwhelming before it's even started.",
    automateLabel: 'AI handles my morning',
    liveLabel: "I'll get up",
    automateConsequence: 'Your AI clone joins the standup, sends the right messages, sounds exactly like you. You stayed in bed. The day started without you.',
    liveConsequence: 'You dragged yourself up, made coffee, and slowly came alive. That quiet, slow start? That\'s where resolve is built.'
  },
  {
    emoji: '🎂',
    situation: "Your best friend's birthday is today. You want to send them something real, something that actually says what they mean to you — but you're staring at a blank text box.",
    automateLabel: 'Generate it',
    liveLabel: 'Write it myself',
    automateConsequence: 'The message was warm, articulate, perfectly worded. They liked it. But you didn\'t write it. They were moved by something you never actually felt.',
    liveConsequence: 'It was messy and imperfect and completely yours. They read it three times. That\'s what people keep.'
  },
  {
    emoji: '😬',
    situation: "First date. Things were going great, and then — silence. A long, slightly awkward pause where you're both just sitting there. Your brain goes blank.",
    automateLabel: 'AI fills the gap',
    liveLabel: 'Sit with it',
    automateConsequence: 'Your earpiece feeds you the perfect line. They laugh. The moment is saved — by someone else\'s words, for a connection that isn\'t quite real.',
    liveConsequence: 'You both laughed about how awkward it was. That shared vulnerability? That\'s the moment the date actually started.'
  },
  {
    emoji: '💼',
    situation: "You've been stuck on a hard problem at work for three hours. You're frustrated, you've tried six different approaches, and you're starting to question whether you\'re good at this at all.",
    automateLabel: 'Let AI solve it',
    liveLabel: 'Work through it',
    automateConsequence: 'AI cracked it in 8 seconds. Your boss was impressed. You submitted the solution. But you still don\'t understand how it works — and next time, you\'ll reach for AI faster.',
    liveConsequence: 'Hour four, something clicked. That breakthrough — the one you almost gave up on — that\'s the kind of thinking that compounds over a career.'
  },
  {
    emoji: '😔',
    situation: "You said something that hurt someone you care about. You know you owe them an apology, but finding the words feels impossible. The longer you wait, the worse it gets.",
    automateLabel: 'AI writes the message',
    liveLabel: "I'll say it myself",
    automateConsequence: 'The apology was sincere, empathetic, exactly right. They accepted it. You never had to feel the discomfort — or grow from it.',
    liveConsequence: 'It was hard. It was imperfect. But you said it. The relationship didn\'t just recover — it deepened because you showed up when it was uncomfortable.'
  },
  {
    emoji: '📚',
    situation: "Your kid is in bed, looking up at you, asking you to read them a bedtime story. You're tired. You have emails. You have a thousand other things you should probably be doing.",
    automateLabel: 'AI can read it',
    liveLabel: "I'll read it",
    automateConsequence: 'The AI used a warm, animated voice. Your kid loved the story. You got your emails done. They fell asleep without you in the room.',
    liveConsequence: 'You did the voices. You got through half the book before you both drifted off. They\'ll remember that. You will too.'
  },
  {
    emoji: '📞',
    situation: "Your closest friend calls. They're going through something hard — a breakup, a loss, they don't even know what they need. They just need to talk. You're exhausted.",
    automateLabel: 'AI listens for me',
    liveLabel: "I'm here",
    automateConsequence: 'Your AI companion listened, validated, responded with warmth. Your friend felt heard. You were never actually there. Friendship, outsourced.',
    liveConsequence: 'You listened. You said the wrong things sometimes. But you were present. That\'s what they needed — not solutions. Just you.'
  },
  {
    emoji: '🎨',
    situation: "You're working on your own creative project — something personal. You've been staring at a blank page for an hour. Nothing. Just pressure and doubt and the cursor blinking.",
    automateLabel: 'AI generates it',
    liveLabel: "I'll struggle through",
    automateConsequence: 'The AI delivered something polished, original, impressive. You submitted it as your own. But the blank page taught you nothing — because you never had to face it.',
    liveConsequence: 'It was rough. Frustrating. Then something unexpected appeared — something that could only have come from you. The blank page was the point.'
  },
  {
    emoji: '🌍',
    situation: "The biggest decision of your life is in front of you. A job offer across the world. Or staying. The stakes are real. Both options feel right and wrong. You don\'t know what to choose.",
    automateLabel: 'AI decides',
    liveLabel: 'I decide',
    automateConsequence: 'The AI ran the analysis. Weighted your values, your goals, your risk tolerance. It gave you the optimal choice. You followed it. The decision was correct. But it was never yours.',
    liveConsequence: 'You sat with the uncertainty. You chose. Maybe it wasn\'t optimal — but it was your life moving in a direction you picked. That agency is everything.'
  },
  {
    emoji: '💍',
    situation: "You're getting married. You need to write your vows. You want them to mean something — to actually say what this person is to you. But you\'ve been staring at the page for days.",
    automateLabel: 'AI writes them',
    liveLabel: 'From the heart',
    automateConsequence: 'The vows were beautiful. Everyone cried. Your partner was moved. But you stood at the altar and read words you didn\'t write, about a love you couldn\'t find words for yourself.',
    liveConsequence: 'They weren\'t perfect. Your voice broke twice. You crossed out and rewrote a dozen times. When you finally read them, they sounded exactly like you. That\'s the only way they could have.'
  }
];

const RESULT_TIERS = [
  {
    min: 0, max: 2,
    emoji: '🌱',
    title: 'Still here. Still human.',
    message: 'You chose to show up for your own life, even when it was hard. That\'s rarer than it sounds.',
    clickLine: null,
    cssClass: 'result-zero'
  },
  {
    min: 3, max: 5,
    emoji: '🌫️',
    title: 'Starting to disappear.',
    message: 'You automated the uncomfortable parts. But that\'s exactly where growth, connection, and meaning hide.',
    clickLine: null,
    cssClass: 'result-low'
  },
  {
    min: 6, max: 8,
    emoji: '👻',
    title: 'Mostly absent from your own story.',
    message: 'You were there — technically. The AI showed up so you didn\'t have to. But who was actually living it?',
    clickLine: 'In Click, he got to rewind. You don\'t.',
    cssClass: 'result-mid'
  },
  {
    min: 9, max: 10,
    emoji: '📦',
    title: 'You automated your life. It ran without you.',
    message: 'Optimal. Efficient. Completely empty. Every hard, boring, uncomfortable moment you skipped was the life itself.',
    clickLine: 'In Click, he got to rewind. You don\'t.',
    cssClass: 'result-high'
  }
];

// ── Game State ───────────────────────────────────────────────────
const gameState = {
  current: 0,
  automatedCount: 0,
  choices: [],   // 'auto' | 'live' per scenario
  active: false
};

// ── DOM refs (game) ──────────────────────────────────────────────
const gameModal     = document.getElementById('gameModal');
const gameOverlay   = document.getElementById('gameOverlay');
const gameClose     = document.getElementById('gameClose');
const gameBtn       = document.getElementById('gameBtn');
const gameStartBtn  = document.getElementById('gameStartBtn');
const gameIntro     = document.getElementById('gameIntro');
const gameScenario  = document.getElementById('gameScenario');
const gameResult    = document.getElementById('gameResult');
const gameDots      = document.getElementById('gameDots');
const gamePct       = document.getElementById('gamePct');
const gameCard      = document.getElementById('gameCard');
const cardEmoji     = document.getElementById('cardEmoji');
const cardNum       = document.getElementById('cardNum');
const cardSituation = document.getElementById('cardSituation');
const automateBtn   = document.getElementById('automateBtn');
const liveBtn       = document.getElementById('liveBtn');
const automateLabel = document.getElementById('automateLabel');
const liveLabel     = document.getElementById('liveLabel');
const consequenceText = document.getElementById('consequenceText');
const resultEmoji   = document.getElementById('resultEmoji');
const resultPctBig  = document.getElementById('resultPctBig');
const resultTitle   = document.getElementById('resultTitle');
const resultMessage = document.getElementById('resultMessage');
const resultClickLine = document.getElementById('resultClickLine');
const gameShareBtn  = document.getElementById('gameShareBtn');
const gameReplayBtn = document.getElementById('gameReplayBtn');

// ── Open / Close ─────────────────────────────────────────────────
function openGame() {
  gameModal.classList.add('open');
  document.body.style.overflow = 'hidden';
  resetGame();
  showScreen(gameIntro);
}

function closeGame() {
  gameModal.classList.remove('open');
  document.body.style.overflow = '';
}

function resetGame() {
  gameState.current      = 0;
  gameState.automatedCount = 0;
  gameState.choices      = [];
  gameState.active       = false;
  consequenceText.textContent = '';
  consequenceText.classList.remove('visible');
  gameResult.className   = 'game-screen game-screen--hidden';
}

function showScreen(target) {
  [gameIntro, gameScenario, gameResult].forEach(s => {
    if (s === target) {
      s.classList.remove('game-screen--hidden');
    } else {
      s.classList.add('game-screen--hidden');
    }
  });
}

// ── Progress dots ────────────────────────────────────────────────
function renderDots(currentIndex, choices) {
  gameDots.innerHTML = '';
  SCENARIOS.forEach((_, i) => {
    const dot = document.createElement('span');
    dot.className = 'game-dot';
    if (i < currentIndex) {
      dot.classList.add('completed');
      if (choices[i] === 'auto') dot.classList.add('automated');
    } else if (i === currentIndex) {
      dot.classList.add('current');
    }
    gameDots.appendChild(dot);
  });

  const pct = currentIndex === 0 ? 0 : Math.round((choices.filter(c => c === 'auto').length / currentIndex) * 100);
  gamePct.textContent = pct + '% automated';
  gamePct.classList.toggle('alarming', pct >= 60);
}

// ── Render a scenario ────────────────────────────────────────────
function renderScenario(index) {
  const s = SCENARIOS[index];
  cardEmoji.textContent     = s.emoji;
  cardNum.textContent       = `Situation ${index + 1} of ${SCENARIOS.length}`;
  cardSituation.textContent = s.situation;
  automateLabel.textContent = s.automateLabel;
  liveLabel.textContent     = s.liveLabel;
  consequenceText.textContent = '';
  consequenceText.classList.remove('visible');
  automateBtn.disabled = false;
  liveBtn.disabled     = false;
  automateBtn.classList.remove('selected');
  liveBtn.classList.remove('selected');

  // Slide in from right
  gameCard.classList.add('slide-in-right');
  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      gameCard.classList.remove('slide-in-right');
    });
  });

  renderDots(index, gameState.choices);
}

// ── Handle a choice ──────────────────────────────────────────────
function handleChoice(automated) {
  if (gameState.active) return;
  gameState.active = true;

  const s = SCENARIOS[gameState.current];
  const choice = automated ? 'auto' : 'live';
  gameState.choices.push(choice);
  if (automated) gameState.automatedCount++;

  // Visual feedback
  automateBtn.disabled = true;
  liveBtn.disabled     = true;
  (automated ? automateBtn : liveBtn).classList.add('selected');

  consequenceText.textContent = automated ? s.automateConsequence : s.liveConsequence;
  consequenceText.classList.add('visible');

  // Advance after 2 seconds
  setTimeout(() => {
    gameState.current++;
    gameState.active = false;
    if (gameState.current >= SCENARIOS.length) {
      // Slide card out, then show result
      gameCard.classList.add('slide-out-left');
      setTimeout(() => {
        gameCard.classList.remove('slide-out-left');
        showResult();
      }, 350);
    } else {
      // Slide card out, then render next
      gameCard.classList.add('slide-out-left');
      setTimeout(() => {
        gameCard.classList.remove('slide-out-left');
        renderScenario(gameState.current);
      }, 350);
    }
  }, 2000);
}

// ── Show result ──────────────────────────────────────────────────
function showResult() {
  const count = gameState.automatedCount;
  const pct   = Math.round((count / SCENARIOS.length) * 100);
  const tier  = RESULT_TIERS.find(t => count >= t.min && count <= t.max);

  resultEmoji.textContent     = tier.emoji;
  resultPctBig.textContent    = pct + '%';
  resultTitle.textContent     = tier.title;
  resultMessage.textContent   = tier.message;

  if (tier.clickLine) {
    resultClickLine.textContent = tier.clickLine;
    resultClickLine.style.display = '';
  } else {
    resultClickLine.style.display = 'none';
  }

  showScreen(gameResult);
  // Add tier class to result screen for color theming
  gameResult.className = `game-screen ${tier.cssClass}`;
}

// ── Event listeners ──────────────────────────────────────────────
gameBtn.addEventListener('click', openGame);
gameClose.addEventListener('click', closeGame);
gameOverlay.addEventListener('click', closeGame);

gameStartBtn.addEventListener('click', () => {
  showScreen(gameScenario);
  renderScenario(0);
});

automateBtn.addEventListener('click', () => handleChoice(true));
liveBtn.addEventListener('click',     () => handleChoice(false));

gameShareBtn.addEventListener('click', () => {
  const count  = gameState.automatedCount;
  const pct    = Math.round((count / SCENARIOS.length) * 100);
  const tier   = RESULT_TIERS.find(t => count >= t.min && count <= t.max);
  const text   = `I automated ${pct}% of my life on SkipLife.ai — "${tier.title}". Try it: ${window.location.href}`;

  if (navigator.clipboard) {
    navigator.clipboard.writeText(text).then(() => showToast());
  } else {
    showToast();
  }
});

gameReplayBtn.addEventListener('click', () => {
  resetGame();
  showScreen(gameIntro);
});

// ESC to close
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && gameModal.classList.contains('open')) closeGame();
});
