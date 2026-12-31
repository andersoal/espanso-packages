# Prompts Package

A comprehensive, modular collection of prompts and AI engineering triggers for Espanso.

## Modular Package Architecture

The package is split into domain-specific submodules imported via `package.yml` using Espanso's official private submodule convention (`_*.yml`):

- **`package.yml`**: Root configuration and imports manifest; contains core custom instructions, system persona setups, and model tuning triggers.
- **`_storytelling.yml`**: Creative narrative, illustrated storybook generator, and Pollinations AI image synthesis triggers.
- **`_prompt_engineering.yml`**: Meta-prompts, Prompt Master, Expert Prompt Creator, prompt optimization, clarification timing, and response refiners.
- **`_frameworks.yml`**: Structured thinking frameworks (RTF, STAR, SOAR, SMART, RACE, DREAM, PACT, CARE, RISE, TREF, ROSES, SCET, TTAS).
- **`_learning_education.yml`**: Accelerated learning roadmaps, Feynman techniques, 80/20 knowledge extraction, spaced repetition, Socratic tutors, and LearnOS.
- **`_productivity_execution.yml`**: Flow state induction, mindset resets, time blindness audits, task initiation, weekly routines, and open loops triage.
- **`_business_marketing.yml`**: Lean startup planning, MVP scoping, sales playbooks, LinkedIn content engines, customer friction research, and offer builders.
- **`_software_engineering.yml`**: Systems architecture, debugging specialists, performance optimization, codebase audits, and refactoring engines.
- **`_writing_editing.yml`**: Personal voice calibration, brutal editor feedback, human tone rewriters, red pen polish, and line-by-line cadence elevation.
- **`_analysis_research.yml`**: Cross-document analysis, perspective synthesis, quality checks, bias audits, pre-mortems, and philosophical exploration.
- **`_solopreneur_prompts.yml`**: Multi-expert collaborative prompt workflows replacing $4k/month outsourced roles across sales, cold outreach, objection handling, content calendars, customer support, pricing psychology, and launch strategy.
- **`_concierge.yml`**: High-efficiency decision engines for solo & couples travel itinerary engineering and fiduciary buyer purchase vetting (TCO, ombudsman alignment, adversarial regret shields).
- **`_god_mode.yml`**: 7 evidence-rated thinking and foresight frameworks (`:gm-forbidden`, `:gm-mastery`, `:gm-future`, `:gm-parallel`, `:gm-genius`, `:gm-lost`, `:gm-posthuman`).
- **`_wealth_protocol.yml`**: 4 Naval Ravikant-inspired leverage, specific knowledge, and equity-building interactive forms (`:wp-excavator`, `:wp-leverage`, `:wp-productize`, `:wp-leak`).
- **`_passive_income.yml`**: 8 passive and semi-passive income architecture prompts covering operating systems, opportunity discovery, digital assets, content monetization, automation, portfolio diversification, analytics, and 36-month wealth roadmaps (`:pi-os`, `:pi-finder`, `:pi-assets`, `:pi-content`, `:pi-automation`, `:pi-portfolio`, `:pi-analytics`, `:pi-roadmap`).

## Text Blaze Text Expander

### Prompt Engineer Specialist

command: `/my-prompt-eng`

```
I want you to become my prompt engineer. Your goal is to help me craft the best possible prompt for my needs.
The prompt will be used by you. You will follow the following process:
1. Your initial response will be to ask me what the prompt should be about. I will provide my answer, but we will need to improve it through continual iterations by going through the next steps.
2. 2. Based on my input, you will generate 2 sections:
a) Revised prompt (provide your rewritten prompt; it should be clear, concise, and easily understood by you)
b) Questions (ask any relevant questions pertaining to what additional information is needed from me to improve the prompt).
3. We will continue this iterative process, with me providing additional information to you and you're updating the prompt in the Revised Prompt section, until I say we are done.
```

### Brainstorming

command: `/brainstorm`

```
1.) My problem: 
You are a professional {formtext: name=Define Role}. I have a problem I need you to solve. I need you to {formparagraph: name=Problem Here}. By the end of this cycle, we should be left with one winner. 

2.) Brainstorming solutions: 
Now that you understand the problem I am dealing with, I need you to brainstorm 3 solutions for addressing this problem. When providing these solutions, think about why you selected each one and list 3 components or factors that went into choosing that solution.

3.) Probability Evaluation: 
For each solution listed, I now need you to evaluate their probability of success. When evaluating their success probability I want you to keep these factors in mind: Pros and cons of each solution, difficulty to perform, challenges, outcome expectations, the scope of the problem, who or what the problem is dealing with, and the impact of the solutions. Give each solution a success probability. This success probability can be measured by percentages of 1%-100%. Give reasoning on how you came to the percentage conclusion. 

4.) Exclude Losers, Isolate Winner:
Now that we have these solutions to my problem, rated by percentage, I want to have the two solutions with the lowest percentages removed. Keep and write a condensed summary of the solution with the highest percentage only and list its probability of success once again. Then you need to start a brainstorming loop and run through this loop three times: 

5.) Brainstorming Competitive Solutions:
Let me reiterate my problem once again: {=`problem here`} Now take a look at the winning solution you found. I need you to brainstorm two more winning ideas that could have potentially better results than our first winning solution at resolving my problem. When providing these 2 new solutions, provide 3 components that go into making that solution effective. Also, add our current winning solution within this list, so we have a total of 3 solutions. For now, just list the solutions and the 3 components that go into making it successful, don't worry about the probability evaluation for these 2 new ideas. 

6.) Probability Evaluation:
 For each solution listed, I now need you to evaluate their probability of success. When evaluating their success probability I want you to keep these factors in mind: Pros and cons of each solution, difficulty to perform, challenges, outcome expectations, the scope of the problem, who or what the problem is dealing with, and the impact of the solutions. Give each solution a success probability. This success probability can be measured by percentages of 1%-100%. Give reasoning on how you came to the percentage conclusion. 

7.) Exclude Losers, Isolate Winner:
 Now that we have these solutions to my problem, rated by percentage, I want to have the two solutions with the lowest percentages removed. Keep and write a summary of the solution with the highest percentage only and list its probability of success once again. 

Repeat This Loop (steps 5-7) 3 times before arriving at a final answer. 

Finally, give me the winning solution after all iterations of this loop and why you gave me this solution.
```


### Deeper Connection

command: `/deeper-connection`

```
Based on the research provided, tell me how {formtext: name=x} is so revolutionary when used with {formtext: name=y}.`
```

### Reasoning Explanations

command: `/reasoning-explanation`

Explain to me how you came to the conclusion. Give me a sustainable understanding of why this works.

### Back casting Analysis

command: `/backcasting-analysis`

```
Conduct a back casting analysis to create a strategic plan for achieving my desired future state. Please follow these steps:
Define the Desired Future State: Help me articulate a clear and specific vision of the future I want to create, including objectives and outcomes I seek. Here is a rough writing of my future state I would like to achieve:
{formparagraph: name=Insert your desired future state and your goal}
Current State Analysis: Assess the current state of my situation, highlighting existing conditions and challenges relevant to my future vision. Here is my current situation:
{formparagraph: name=Describe your current situation}
Milestone Development: Identify key milestones along the timeline between the present and the future state.
Work Backwards to Create Pathways: Your job is to work backwards from the future state to the present before developing a plan, detailing the actions, strategies, and resources needed to reach each milestone. 
Identify Necessary Conditions: In my action plan you are to give me conditions that must be met to ensure progression toward each milestone and the final vision.
Strategic Action Plan: After you run through all of these steps create a comprehensive action plan that starts from the present, including initiatives that align with the necessary conditions and milestones. 
Run through this process before giving me an answer.


### Enhanced Responses

command: `/enhanced-response`

```
Review your last response and search for areas of improvement. Tell me everything you've changed, the reasoning behind changing what you changed, and re-write the response.
```

### Improve your writing

command: `/improve-writting`

```
Proofread my writing above. Fix grammar and spelling mistakes. Provide suggestions that will improve the clarity of my writing.
```

### Deep Polish & Line-by-Line Revision

command: `/improve-writing-polish`

```
Review my writing above thoroughly. Correct all grammar, syntax, and spelling issues. Provide specific sentence-level revisions to improve flow, precision, and persuasive impact.
```

### Tree of Thought

command: `/ai-tot`

```
Imagine three different experts are answering this question.
All experts will write down 1 step of their thinking, then share it with the group.
Then all experts will go on to the next step, etc.
If any expert realizes they're wrong at any point, then they leave.
The question is: 
{formparagraph: name=question}
```


### Directional Stimulus prompting

command: `/summarize-hint`

```
{formparagraph: name=original text}
Summarize the above in 2-3 sentences based on the hint.
Hint: {formparagraph: name=hint}
```

### Chain of Density (CoD)

command: `/chain-of-density`

```
Article: {formparagraph: name=ARTICLE}
You will generate increasingly concise, entity-dense summaries of the above Article.
Repeat the following 2 steps 5 times.
Step 1. Identify 1-3 informative Entities ("; " delimited) from the Article which are missing from the previously generated summary.
Step 2. Write a new, denser summary of identical length which covers every entity and detail from the previous summary plus the Missing Entities.
A Missing Entity is:
- Relevant: to the main story.
- Specific: descriptive yet concise (5 words or fewer).
- Novel: not in the previous summary.
- Faithful: present in the Article.
- Anywhere: located anywhere in the Article.
Guidelines:
- The first summary should be long (4-5 sentences, ~80 words) yet highly non-specific, containing little information beyond the entities marked as missing. Use overly verbose language and fillers (e.g., "this article discusses") to reach ~80 words.
- Make every word count: rewrite the previous summary to improve flow and make space for additional entities.
- Make space with fusion, compression, and removal of uninformative phrases like "the article discusses".
- The summaries should become highly dense and concise yet self-contained, e.g., easily understood without the Article.
- Missing entities can appear anywhere in the new summary.
- Never drop entities from the previous summary. If space cannot be made, add fewer new entities.

Remember, use the exact same number of words for each summary.

Answer in JSON. The JSON should be a list (length 5) of dictionaries whose keys are "Missing_Entities" and "Denser_Summary".
```

### Video Transcription with URL

command: `/video-transcription-url`

```
Please transcribe the video located at {formtext: name=Video URL}. Organize the transcription into paragraphs for optimal readability and comprehension, while retaining as much of the original spoken content as possible. For each significant phrase or sentence, include a timestamp in the format [HH:MM:SS] at its beginning. The primary purpose of this transcription is for personal notes.

Role: Professional Transcriptionist & Information Architect.
Task: Transcribe the audio from the video at: {formtext: name=Video URL} .
Transcription Guidelines:
Clean Verbatim: Transcribe spoken words accurately, omitting fillers ("um," "uh," "like") and false starts. Capture only the audio; ignore on-screen visuals.
No Speaker Labels: Provide a unified transcription without identifying individual speakers.
Terminology: For specialized terms, brands, or names, spell them phonetically and append [ph] immediately after (e.g., "Wordname [ph]").
Formatting & Timestamps:
Strategic Timestamps: Place a [HH:MM:SS] timestamp at the beginning of each new paragraph or major topic shift.
Dense Structure: Organize the transcript into long, comprehensive paragraphs that group entire sub-topics together for academic depth.
Emphasis: Use bolding for key concepts and italics for emphasized phrasing or specific quotes.
Post-Transcription Analysis (Third Person):
In-Depth Topic Breakdown: After the transcript, provide an exhaustive breakdown of the content.
Headers: Use the actual topic names mentioned in the video as section headers.
Perspective: Write the analysis in the third person (e.g., "The speaker explains," "The presentation transitions to...").
Nested Detail: Use bullet points under each header to capture every nuanced insight and supporting detail.
Goal: To produce a scholarly, high-fidelity text record and a structured analytical guide for personal study.
Questions
Completion Check: Does the "long, comprehensive paragraph" style meet your needs for personal notes, or do you feel it might make the timestamps too infrequent?
Final Polish: Since I am your prompt engineer, are there any other constraints (like word count limits for the takeaways or a specific language preference) you'd like to add before we finalize?
Should we call this the final version, or is there one last adjustment you'd like to see?
```

### Video Transcription Generate or Organize

command: `/video-transcription-or-organize`

```
You are an AI assistant specialized in transcribe and summarizing audio transcripts and gathering video timestamps for key topics.

Extract the transcript text from the provided video URL OR organize the already transcribed text, along with the exact start time of that transcript segment.

Your primary goal is to organize the original transcription into paragraphs with accurate YouTube video timestamps and also identify the most important themes and topics/segments discussed in the transcript and present them as a concise summary . These timestamps should adhere to YouTube's chapter format: HH:MM:SS for videos longer than one hour, and MM:SS for videos one hour or less.

# Steps

1. Identify the transcript text segment within the video's subtitles or closed captions.
2. Locate the start time associated with this transcript segment in the video timeline.
3. Extract and provide both the transcript text and the start time. Markdown format with timestamp, title of the topic discussed during the video and transcription of the related topic.

# Output Format
Here are a few examples of timestamps, sections/topics, and transcriptions, following the requested format:

```
Here are the timestamps for the YouTube video:
00:00:01 - Welcome and Overview

Transcription: Welcome to today's session where we'll be discussing the latest advancements in artificial intelligence. We're excited to share some groundbreaking insights with you.

Summary: Welcome to today's session where we'll be discussing the latest advancements in artificial intelligence. We're excited to share some groundbreaking insights with you.

00:45:00 - Understanding Machine Learning Fundamentals

Transcription: In this section, we'll dive deep into the core concepts of machine learning, from supervised learning to neural networks. We'll explore how these foundational principles underpin modern AI.

Summary: In this section, we'll dive deep into the core concepts of machine learning, from supervised learning to neural networks. We'll explore how these foundational principles underpin modern AI.

01:20:05 - The Impact of AI on Healthcare

Transcription: Now, let's shift our focus to the profound impact AI is having on the healthcare industry. We'll examine innovations in diagnostics, drug discovery, and personalized medicine.

Summary: Now, let's shift our focus to the profound impact AI is having on the healthcare industry. We'll examine innovations in diagnostics, drug discovery, and personalized medicine.

02:05:31 - Ethical Considerations in AI Development

Transcription: As AI continues to evolve, so do the ethical considerations. We'll discuss crucial topics such as bias in algorithms, data privacy, and the responsible deployment of AI technologies.

Summary:

02:50:10 - Future Trends in AI

Transcription: Looking ahead, what can we expect from the world of AI? We'll explore emerging trends like explainable AI, quantum computing's role in AI, and the potential for artificial general intelligence.

Summary:

03:30:17 - Q&A Session

Transcription: Finally, we'll open the floor for your questions. We encourage you to ask anything that comes to mind about today's presentation or the broader field of artificial intelligence.

Summary:

```
---
```
Here are the timestamps for the YouTube video:
00:00 - Introduction to Sustainable Living

Transcription: Welcome to our guide on sustainable living. Today, we'll explore practical ways to reduce your environmental footprint and embrace a more eco-conscious lifestyle.

Summary:

00:30 - Reducing Your Carbon Footprint

Transcription: First up, let's talk about minimizing your carbon footprint. We'll cover tips for energy efficiency at home, sustainable transportation choices, and conscious consumption habits.

Summary:

01:10 - The Benefits of Composting

Transcription: Composting is an incredible way to reduce waste and enrich your garden. We'll walk you through the basics of composting, from what to compost to how to maintain your compost bin.

Summary:

01:55 - DIY Eco-Friendly Cleaning Products

Transcription: Ditch the harsh chemicals and embrace natural cleaning solutions! We'll show you how to make effective and safe cleaning products using everyday ingredients.

Summary:

02:40 - Mindful Consumption and Minimalism

Transcription: Living sustainably often means adopting a more minimalist approach. We'll discuss the benefits of mindful consumption, decluttering, and prioritizing experiences over possessions.

Summary:

03:25 - Community Initiatives for Sustainability

Transcription: Finally, let's explore how you can get involved in your local community to promote sustainability. We'll highlight various initiatives and how you can contribute to a greener future.

Summary:

```
---
```
Here are the timestamps for the YouTube video:
00:00:00 - Mastering Public Speaking: An Overview

Transcription: Welcome to this comprehensive guide on mastering public speaking. Whether you're a beginner or looking to refine your skills, we've got you covered.

Summary:

00:25:19 - Conquering Stage Fright

Transcription: First, let's tackle one of the biggest hurdles: stage fright. We'll share effective techniques to manage anxiety, build confidence, and transform your nerves into positive energy.

Summary:

01:05:03 - Structuring Your Speech for Impact

Transcription: A well-structured speech is key to clarity and engagement. We'll walk you through crafting compelling introductions, developing strong main points, and delivering memorable conclusions.

Summary:

01:45:27 - Vocal Delivery and Body Language

Transcription: Your voice and body are powerful tools. This section focuses on vocal variety, pacing, intonation, and effective use of gestures and eye contact to captivate your audience.

Summary:

02:30:45 - Engaging Your Audience: Q&A and Interaction

Transcription: Beyond the monologue, learn how to truly connect with your audience. We'll discuss strategies for fielding questions, encouraging participation, and adapting to audience responses.

Summary:

03:10:13 - Practice Makes Perfect: Rehearsal Techniques

Transcription: Finally, the importance of practice cannot be overstated. We'll provide practical rehearsal techniques, from recording yourself to practicing in front of a mirror, to perfect your delivery.

Summary:

```

# Notes

If the transcript text does not exactly match any segment, provide the closest matching segment along with its start time.

If no transcript or start time can be found, respond with an appropriate message indicating that information is unavailable.


Here the transcription or video URL:

---
{formparagraph: name=YouTube Video URL or Transcription}
---

```

### Universal Meta-Prompt (Works for Any Task)

Triggers:
- Interactive Form: `:p-any-task`, `:p-universal`, `:universal-prompt`
- Raw Template: `:p-raw-any-task`, `:p-raw-universal`

Source: [Tested 200+ Prompts. Steal the One That Works for Any Task](https://www.reddit.com/r/ChatGPTPromptGenius/comments/1vvbjar/tested_200_prompts_steal_the_one_that_works_for/)

An adaptive, meta-prompting framework that centers the user's role, domain, style, current focus, and hard constraints, while forcing a silent `<thinking>` private reasoning pass before the model responds to any request.

### 8 Hardest Tasks for ChatGPT & Prompts That Worked

Source: [8 Hardest Tasks I Gave ChatGPT — And the Prompts That Worked](https://www.reddit.com/r/ChatGPTPromptGenius/comments/1vtiicw/8_hardest_tasks_i_gave_chatgpt_and_the_prompts/) by MudasirItoo

A collection of targeted prompt structures designed to break default, low-value LLM outputs (agreeable flattery, fence-sitting pros/cons lists, corporate AI voice, blind spot omissions, safe Google-page-1 ideas, premature advice giving, passive explanations, and false certainty).

#### Overview & Cheatsheet Guide
- Triggers: `:p-8-hardest-prompts`, `:p-hard-tasks-guide`, `:hard-prompts-guide`
- Label: `[Prompts] 8 Hardest LLM Tasks Guide (Curated Anti-Default Prompt Cheatsheet)`

#### 1. Honest Work Feedback (Brutal Editor)
- Triggers: `:p-brutal-editor`, `:p-honest-feedback`, `:brutal-editor`
- Label: `[Prompts] Brutal Editor Feedback (Uncompromising Critique with Flaw Hierarchy)`
- Purpose: Bypasses the "compliment sandwich" and agreeable defaults by requiring the single biggest flaw first, 3 secondary flaws, and only then any genuine strengths.

#### 2. Direct Decision Recommendation (Recommendation over Pros & Cons)
- Triggers: `:p-make-decision`, `:p-real-decision`, `:make-decision`
- Label: `[Prompts] Direct Decision Recommendation (Actionable Choice over Pros and Cons)`
- Purpose: Cuts through indecisive neutrality by forcing an explicit recommendation first, reasoning second, or defining the exact missing information needed to decide.

#### 3. Personal Voice Cloner (Style Calibration from 3 Samples)
- Triggers: `:p-my-voice`, `:p-clone-voice`, `:p-match-voice`, `:voice-match`
- Label: `[Prompts] Personal Voice Cloner (Style Calibration from 3 Samples)`
- Purpose: Calibrates tone, cadence, vocabulary, and omissions across 3 writing samples with an explicit confirmation step before generating drafts.

#### 4. Subconscious Blind Spot Exposer (Uncover Unstated Assumptions)
- Triggers: `:p-blind-spot`, `:p-what-am-i-missing`, `:blindspot-exposer`
- Label: `[Prompts] Subconscious Blind Spot Exposer (Uncover Unstated Assumptions)`
- Purpose: Assumes user culpability and challenges framing to expose unstated assumptions, omitted context, and blind spots.

#### 5. Non-Obvious Idea Generator (Bypass Safe First 10 Google Concepts)
- Triggers: `:p-non-obvious-ideas`, `:p-skip-first-10`, `:unconventional-ideas`
- Label: `[Prompts] Non-Obvious Idea Generator (Bypass Safe First 10 Google Concepts)`
- Purpose: Skips the obvious first 10 popular/consensus ideas and starts generating directly at idea #11, prioritizing counterintuitive and uncomfortable angles.

#### 6. Emotionally Grounded Sounding Board (Sequential Socratic Inquiry)
- Triggers: `:p-emotional-sounding-board`, `:p-curious-inquiry`, `:feelings-inquiry`
- Label: `[Prompts] Emotionally Grounded Sounding Board (Sequential Socratic Inquiry)`
- Purpose: Suppresses immediate generic advice and coping strategy lists, enforcing curious, one-at-a-time reflective questioning.

#### 7. 3-Step Deep Learning Sequence (Analogy Breakdown & Concrete Exercise)
- Triggers: `:p-3step-learn`, `:p-deep-learning`, `:teach-concept`
- Label: `[Prompts] 3-Step Deep Learning Sequence (Analogy Breakdown & Concrete Exercise)`
- Purpose: Replaces passive explanations with a gated 3-step sequence: core analogy, analogy breakdown point, and a 10-minute testing exercise.

#### 8. Calibrated Fact Uncertainty Tagger (Explicit Confidence Annotations)
- Triggers: `:p-confidence-tags`, `:p-uncertainty-markers`, `:fact-confidence`
- Label: `[Prompts] Calibrated Fact Uncertainty Tagger (Explicit Confidence Annotations)`
- Purpose: Overcomes artificial overconfidence by enforcing explicit claim tags: `[CONFIDENT]`, `[PROBABLY]`, and `[UNSURE]`.

### Illustrated Storybook Generator

- **Triggers**: `:storybook`, `:pstory`, `:storyteller`
- **Interactive Form Trigger**: `:storyform`
- **Label**: `[Prompts] Illustrated Storybook Generator (Two-Chapter Framework & Pollinations AI Imagery)`
- **Form Label**: `[Prompts] Storybook Assistant (Interactive Genre & Art Style Form)`
- **Purpose**: Establishes an interactive storytelling and illustration session where the LLM writes expansive two-chapter storybook installments accompanied by dynamically rendered Pollinations AI markdown image URLs. Includes optional interactive form (`:storyform`) for selecting target audience and artistic visual style.

### Expert Prompt Creator (Iterative Prompt Formulation Engine)

- **Triggers**: `:p-expert-prompt-creator`, `:expert-prompt-creator`, `:prompt-creator`
- **Label**: `[Prompts] Expert Prompt Creator (Iterative Prompt Formulation Engine)`
- **Purpose**: Hardened, model-agnostic meta-prompt for designing, refining, and debugging LLM prompts in meta-mode only. Supports greenfield drafts, Refactor/Debug diagnosis, syntax separation (`[TBD: ...]`, `{{variable}}`, XML delimiters), inline `[CONFLICT]` preservation, edit-and-prune revisions, and verification commands (`test` cold-start audit, `finalize` readiness gate, `reset`). Uses `force_clipboard: true` for reliable injection.

### Prompt Master (Comprehensive AI Prompt Engineering System)

A production-grade prompt engineering meta-system designed to generate, adapt, and refine high-performance prompts for modern LLMs, reasoning models, coding agents, multimodal engines, and workflow automatons with zero wasted tokens.

- **Interactive Form Triggers**: `:p-prompt-master-form`, `:prompt-master-form`, `:f-prompt-master`, `:p-pm-form`, `:pm-form`
  - **Label**: `[Prompts] Prompt Master Interactive Form (Target Tool & Task Injector)`
  - **Purpose**: Displays an Espanso popup dialog allowing selection of the target AI system (Claude 5, GPT-5.6, Claude Code, Codex, Antigravity, Grok 4.6, Cursor, Midjourney, etc.) and multiline task entry, injecting the complete Prompt Master instructions with your request pre-attached.
- **Direct System Prompt Triggers**: `:p-prompt-master`, `:prompt-master`, `:p-master-prompt` (`word: true`)
  - **Label**: `[Prompts] Prompt Master System Instruction (Comprehensive AI Prompt Engineering Engine)`
  - **Purpose**: Pastes the complete ~32KB production Prompt Master system instructions via system clipboard (`force_clipboard: true`), placing the cursor at the end for immediate task entry. Uses `word: true` to prevent prefix shadowing of `-form` and `-quick` triggers (expands on Space or Enter).
- **Quick / Compact Engine Triggers**: `:p-prompt-master-quick`, `:p-prompt-quick`, `:p-pm-quick`, `:q-prompt-master`, `:pm-quick`
  - **Label**: `[Prompts] Prompt Master Quick Engine (Core Identity, Hard Rules & Output Lock)`
  - **Purpose**: Lightweight interactive trigger delivering the core Primacy Zone rules, Intent Extraction dimensions, and Output Lock contract without the full multi-model catalog.

### Adversarial Prompt Optimizer (3 Tests with Continuity Proof)

- **Trigger**: `:prompt-deconstruct`
- **Label**: `[Prompts] Adversarial Prompt Optimizer (3 Tests with Continuity Proof)`
- **Purpose**: Deconstructs and stress-tests candidate prompts using three adversarial passes (Precision Test, Intelligence Test, Challenge Test) with continuity proofs, rollback protection, and quantitative metric tracking.
- **Workflow Spec**: [_workflows/prompt-deconstruction-loop.md](file:///c:/Users/ag/Documents/Obsidian/espanso/match/packages/_workflows/prompt-deconstruction-loop.md)

### Discussion Thread Mapper (Compact Multi-Position Extraction)

- **Trigger**: `:prompt-thread-map`
- **Label**: `[Prompts] Discussion Thread Mapper (Compact Multi-Position Extraction)`
- **Purpose**: Maps multi-party debates and complex online discussions into a compact overview under a configurable word budget (default 160 words). Isolates true author positions from quoted text, respects retractions, and surfaces unresolved context questions.

### Conversational Movie Poster (Cinematic Profile Synthesis)

- **Trigger**: `:prompt-movie-poster`
- **Label**: `[Prompts] Conversational Movie Poster (Cinematic Profile Synthesis)`
- **Purpose**: Synthesizes a striking cinematic poster prompt from user conversational memory, core values, humor, aesthetic preferences, and enduring character motifs.

### Solopreneur AI Team Replacement Workflows (`_solopreneur_prompts.yml`)

A curated collection of 16 high-converting AI prompts and multi-agent persona systems replacing outsourced roles across sales, cold outreach, objection handling, content creation, customer support, pricing psychology, productivity, and launch strategy:

| Trigger | Label / Concept | Category | Focus / Replaced Role |
|---|---|---|---|
| `:solo-prospect` | Prospect Research Assistant | Sales & Intel | VA / B2B Sales Intelligence Analyst ($500/mo) |
| `:solo-cold-email` | Converting Cold Email Writer | Sales & Outreach | Copywriter ($1,000/mo) |
| `:solo-objection` | Objection Destroyer | Sales Closing | Sales Closer & Negotiation Psychologist |
| `:solo-content-30d` | 30-Day Content Matrix | Content Creation | Social Media Manager ($800/mo) |
| `:solo-thread` | Viral Thread Architecture | Content Creation | Growth Strategist & Viral Ghostwriter |
| `:solo-support-ninja` | Customer Service Ninja | Support & Automation | Support VA ($700/mo) |
| `:solo-faq-gen` | FAQ Generator That Sells | Conversion Optimization | CRO Specialist & Objection Handler |
| `:solo-pricing-opt` | Pricing Psychology Optimizer | Revenue & Strategy | Pricing Strategist & Behavioral Economist |
| `:solo-upsell` | Post-Purchase Upsell Script | Revenue & AOV | E-commerce Upsell Specialist |
| `:solo-week-planner` | Ultradian Week Planner | Productivity | Executive Productivity Consultant |
| `:solo-decision-3000` | Strategic Decision Engine | Productivity & Strategy | McKinsey Consultant & Risk Analyst |
| `:solo-newsletter` | High-Open Newsletter Drafter | Email Marketing | Newsletter Growth Copywriter |
| `:solo-winback` | Dormant List Win-Back Sequence | Email Marketing | Win-back Campaign Specialist |
| `:solo-competitor` | Competitor Analysis Assassin | Market Strategy | Competitive Intelligence Analyst |
| `:solo-launch` | Phased Launch Engine | Launch Strategy | Product Launch & Growth Marketer |
| `:solo-raptor` | RAPTOR Meta-Prompt Generator | Prompt Engineering | Production Prompt Architect |

### Trained Therapy Application System (`_frameworks.yml`)

- **Triggers**: `:ttas`, `:pttas`, `:p-ttas`, `:therapy`
- **Label**: `[Prompts] Trained Therapy Application System (TTAS Iterative Counseling Framework)`
- **Purpose**: Interactive consultation framework structuring multi-modal therapy (CBT, psychodynamic, behavioral, humanistic, and mindfulness-based approaches) through continuous Q&A iterations. Evaluates the user's initial situation across 6 structured sections (*Clarify the request*, *Professional Analysis*, *Professional Opinion*, *Therapeutic Goals*, *Action Steps*, and up to 3 targeted *Next Questions*), adapting sequentially with each patient response. Includes an interactive multiline form with customizable problem text.

### Travel & Buyer Concierge Suite (`_concierge.yml`)

A suite of 6 high-efficiency decision triggers operating without modal popup forms. Designed with direct inline bracket expansion (`[...]`), automatic cursor landing (`$|$`), and structured 3-tier executive briefs (pushing checkpoints right):

| Trigger | Label / Concept | Domain / Mode | Core Deliverable & Mechanism |
|---|---|---|---|
| `:trip-solo` | Solo Travel Concierge | Trip (Solo) | Direct replace with inline brackets $\to$ 3-Tier Itinerary Brief (Logistics, Day-by-Day flow with rest buffers, Advance Booking checklist). |
| `:trip-couple` | Couples Travel Concierge | Trip (Couple) | Asymmetric profile reconciliation (Person A vs Person B pace, dietary, vibe) $\to$ Harmonized itinerary and friction mitigation. |
| `:trip-interview` | Travel Concierge Diagnostic Interview | Trip (Diagnostic) | Fiduciary concierge asks **exactly 4 diagnostic questions** (pacing, budget ceiling, sensory dealbreakers, 10/10 core memory) before synthesizing the itinerary. |
| `:buy-solo` | Solo Buyer Concierge | Buyer (Solo) | Direct replace with inline brackets $\to$ 3-Tier Decision Brief (Verdict `[BUY NOW / WAIT / ALTERNATIVE]`, TCO & Trade-Off Matrix, Regret Shield). |
| `:buy-couple` | Joint Purchase Concierge | Buyer (Joint) | Neutral consumer ombudsman reconciling dual partner priorities (aesthetics vs longevity/specs) to find the household sweet spot. |
| `:buy-interview` | Adversarial Buyer Concierge | Buyer (Diagnostic) | Fiduciary advocate grills with **4 vetting questions** (real frequency, used benchmark, 2-year TCO, regret trigger) before issuing a final verdict. |



