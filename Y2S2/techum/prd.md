
PRODUCT REQUIREMENTS
DOCUMENT

SkipLife.ai
"Automate Everything. Experience Nothing."
A satirical viral ad campaign website inspired by the movie Click
IE University — AI Language & Representation Project
Group Project — Session 14–19
March 2026
 
1. Project Overview

Field	Details
Project Name	SkipLife.ai — Viral Ad Campaign Website
Tagline	"Automate Everything. Experience Nothing."
Format	Interactive single-page website (satirical ad / landing page)
Inspiration	Click (2006) — Adam Sandler fast-forwards through life with a remote
Course	AI Language & Representation — IE University
Team Size	3–5 people
Deadline	Session 17 (Build & Submit)

2. The Core Concept

2.1 The Click Parallel
In the movie Click, Michael Newman (Adam Sandler) gets a universal remote that lets him fast-forward through the boring or hard parts of life — arguments with his wife, long work hours, illness, the grind. At first it seems amazing. But the remote starts auto-skipping on its own, and he wakes up decades later having missed his kids growing up, his marriage falling apart, and his father dying — all because he optimized for skipping discomfort.
2.2 The AI Translation
We are living in a real-world version of Click. AI is the new universal remote. People are already using it to skip through:
•	Learning — "Just have ChatGPT write my essay / solve my problem set"
•	Creating — "AI can generate my art / music / content for me"
•	Thinking — "I'll let the AI decide / summarize / form my opinion"
•	Connecting — "AI can write my messages, emails, even my vows"
•	Struggling — "Why go through the hard part if AI can shortcut it?"
The thesis: when you automate away every hard, boring, or uncomfortable part of life, you don't get a better life — you get no life. The struggle IS the experience. The effort IS the meaning.
2.3 Tone & Approach
The website presents itself as a real product (SkipLife.ai) — a satirical, over-the-top AI platform that promises to automate literally everything in your life. The tone starts seductive and exciting, then gradually becomes unsettling as the user scrolls, until the reveal: you just automated away your entire life.
•	First impression: Sleek, Silicon Valley startup vibes. Feels like a real product launch.
•	Midway: The promises get darker and more absurd. Subtle unease builds.
•	The turn: A gut-punch moment where the user realizes what they've "agreed" to give up.
•	The message: A direct, honest call to awareness about AI over-reliance.
 
3. Website Structure & User Journey

The website is a single-page scrolling experience divided into distinct emotional phases. Each section escalates the satire until the reveal.
3.1 Section 1 — The Hook (Hero Section)
Visual: Clean, futuristic landing page. Gradient background (dark to vibrant). A large CTA button pulses invitingly.
Headline: "What if you never had to do anything hard again?"
Subtext: "SkipLife.ai — The AI that handles the boring parts so you don't have to."
CTA Button: "Start Skipping →" (triggers scroll to next section)
Tone: Exciting. Aspirational. Feels like a real product.
3.2 Section 2 — The Features (Escalating Promises)
Presented as a feature showcase grid. Each card shows an AI "feature" that automates a real human experience. They start reasonable and become increasingly disturbing:
Tier 1 — Reasonable (everyone nods along)
•	"Skip the homework" — AI writes your assignments instantly
•	"Skip the commute" — AI handles your meeting notes while you zone out
•	"Skip the small talk" — AI generates perfect conversation starters
Tier 2 — Uncomfortable (wait, should we though?)
•	"Skip the argument" — AI resolves conflicts with your partner for you
•	"Skip the creative struggle" — Why stare at a blank page when AI writes it?
•	"Skip the gym" — AI optimizes your body so you never have to push yourself
Tier 3 — Disturbing (this is wrong)
•	"Skip raising your kids" — AI tutors, parents, and bonds with them for you
•	"Skip grieving" — AI processes your emotions so you don't have to feel
•	"Skip your career" — AI works your job. You just collect the check.
•	"Skip your entire life" — AI lives it for you. Optimally.
3.3 Section 3 — The Counter / Progress Bar
As the user scrolls through the features, a persistent progress bar or counter appears at the top:
"You've automated: 73% of your life"
This number ticks up as they scroll. It starts fun ("12%... 25%...") and becomes alarming ("89%... 96%... 100%"). At 100%, the screen changes dramatically.
3.4 Section 4 — The Reveal / Gut Punch
The screen goes dark. Silence. Then, text appears slowly, line by line:
"Congratulations. You skipped everything."
"The homework that would have taught you to think."
"The argument that would have made your relationship stronger."
"The creative block that would have led to your best work."
"The grief that would have let you say goodbye."
"Your kids don't know you. Your career meant nothing. Your life was optimally efficient — and completely empty."

Then the movie parallel hits:
"In Click, he got to rewind. You don't."
3.5 Section 5 — The Real Message
The dark screen fades to a warm, human-feeling design. The tone shifts from satire to sincerity:
Headline: "AI is incredible. But your life isn't a task to optimize."
Short, punchy copy explaining the real point:
•	AI should augment human experience, not replace it
•	Struggle, boredom, and difficulty are where growth and meaning live
•	The language we use about AI ("automate", "skip", "optimize") shapes how we think about our own lives
•	Being aware of this framing is the first step to using AI well

Final CTA: "Live your life. Use AI to help — not to skip."
 
4. Technical Requirements

4.1 Stack & Platform
Component	Recommendation
Platform	Single HTML/CSS/JS page (or React via Lovable / Anthropic Artifacts)
Hosting	GitHub Pages, Vercel, Netlify, or Google Sites
Design	Canva for assets, Figma for mockups
Animations	CSS scroll-triggered animations, GSAP, or Framer Motion
Progress Bar	JavaScript Intersection Observer API
Mobile	Fully responsive (most viral content is consumed on mobile)
4.2 Key Interactions
1.	Scroll-driven narrative: The page tells a story as you scroll. Each section fades/slides in.
2.	Automation counter: A sticky element tracking "% of life automated" that increments with scroll position.
3.	The transition: At 100%, a dramatic CSS transition (screen goes dark, text fades in slowly, typewriter effect).
4.	Sound design (optional): Subtle UI sounds that shift from pleasant chimes to eerie tones as the user scrolls deeper.
5.	Share mechanic: A prominent share button at the end ("Send this to someone who needs to see it") with OG meta tags for rich previews on social media.
5. Content & Messaging Strategy

5.1 Name & Branding
Primary name: SkipLife.ai
Tagline: "Automate Everything. Experience Nothing."
Alt taglines: "Why live when AI can do it for you?" / "The fast-forward button for your life" / "Efficiency is bliss. Until it isn't."
The branding should feel genuinely slick and desirable at first. Think Notion, Linear, or Arc marketing pages. The satire works best when the surface is indistinguishable from a real startup.
5.2 Language Awareness Angle
This project directly addresses the course theme of AI language and representation:
•	Critique of AI marketing language: Words like "automate", "skip", "optimize", "effortless" frame human experience as inefficiency to be eliminated.
•	Metaphor analysis: The "remote control" metaphor (Click) exposes how we talk about AI as a tool for skipping life rather than enriching it.
•	Non-obvious framing: Goes beyond "AI will take our jobs" to ask: what happens when AI takes our experiences?
•	Irony and humor: The satirical format makes the message memorable and shareable — exactly what the rubric recommends.
5.3 Viral Mechanics
Designed for shareability:
•	Emotional arc: Excitement → unease → gut punch → reflection. This emotional journey is what makes content go viral.
•	Relatable escalation: Everyone has used AI to skip something. The early features feel normal. That's the trap.
•	Quotable moment: "In Click, he got to rewind. You don't." — designed to be screenshotted and shared.
•	Identity trigger: People share content that says something about who they are. Sharing this signals awareness and thoughtfulness.
 
6. Suggested Team Roles & Workload

Role	Owner	Responsibilities
Creative Director	TBD	Overall vision, copy, tone, and narrative flow
Frontend Dev	TBD	Build the website (HTML/CSS/JS or React)
Visual Designer	TBD	UI design, assets, branding, Canva graphics
UX / Interaction	TBD	Scroll animations, progress bar, transitions
Researcher / Writer	TBD	AI language research, course concepts, final message copy

7. Timeline

Phase	Deliverables	Session
Ideation	Concept finalized, PRD approved, roles assigned	S14
Design	Wireframes, copy deck, brand assets	S14–S15
Build	Working website with all sections, animations	S15–S17
Polish	Testing, mobile optimization, share mechanics	S17
Submit	Final URL submitted	S17
Present	Voluntary in-class presentation	S18/19

8. Success Metrics

8.1 Project Rubric Alignment
How SkipLife.ai maps to the assignment criteria:
•	Raises awareness: Directly confronts AI over-reliance through emotional storytelling, not lecturing.
•	Importance of language: Critiques AI marketing vocabulary ("automate", "skip", "optimize") as a framing device.
•	Uses concepts from class: Applies course frameworks on representation, metaphor, and the societal impact of AI narratives.
•	Irony and humor: The entire product IS the satire. The format is the message.
•	Catchy name: "SkipLife.ai" is memorable, shareable, and immediately communicates the concept.
•	Goes beyond the obvious: Doesn't just say "AI bad" — it makes you FEEL the consequence of over-reliance through a carefully designed emotional arc.
8.2 Viral / Impact Targets
•	Average scroll depth > 80% (users complete the experience)
•	Share button clicks (measurable if analytics are added)
•	Social media engagement if team promotes it
•	Classmate reactions during S18/19 presentation
9. Risks & Mitigations

Risk	Impact	Mitigation
"Seems anti-AI"	Misread as technophobic	End message is pro-AI-with-awareness, not anti-AI. Emphasize augmentation.
Too dark / heavy	Turns people off	Keep early sections genuinely funny. The humor earns the emotional weight.
Technically complex	Can't finish in time	Use Lovable/Artifacts for rapid prototyping. MVP = static scroll page.
Not shareable	Low engagement	Design OG tags, mobile-first, and a strong quotable moment for screenshots.
 
10. Appendix: Wireframe Description

Below is a text-based wireframe of the scroll experience for the team to reference during design and development.
[ SCREEN 1 — HERO ]
┌────────────────────────────────────────┐
│  What if you never had to do        │
│  anything hard again?                │
│                                      │
│      [ Start Skipping → ]            │
└────────────────────────────────────────┘
[ SCREEN 2 — FEATURES GRID ]
┌────────────────────────────────────────┐
│  [=====] 34% of life automated       │
│                                      │
│  [Card] [Card] [Card]                │
│  Skip   Skip   Skip the             │
│  HW     Commute Small Talk           │
└────────────────────────────────────────┘
[ SCREEN 3 — THE REVEAL ]
┌────────────────────────────────────────┐
│          [BLACK SCREEN]              │
│                                      │
│  Congratulations.                    │
│  You skipped everything.             │
│                                      │
│  In Click, he got to rewind.         │
│  You don't.                          │
└────────────────────────────────────────┘
[ SCREEN 4 — THE MESSAGE ]
┌────────────────────────────────────────┐
│  AI is incredible. But your life     │
│  isn't a task to optimize.           │
│                                      │
│  Live your life.                     │
│  Use AI to help — not to skip.       │
│                                      │
│  [ Share this → ]                    │
└────────────────────────────────────────┘
