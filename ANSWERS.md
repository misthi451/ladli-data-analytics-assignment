# Ladli Foundation — Data Analytics Assignment

**Candidate:** Misthi Jain · **Date:** 23 December 2026

## 1. Which course did you complete, and how was your learning experience?
Transparent note: I explored Skill for All (skillforall.org), its free Adobe course catalogue, mobile-first short lessons and instant certificate model. I have **not** claimed a certificate in this submission, because completing a course requires registering an account with personal details and then submitting the certificate through the linked Google Form, which also asks for contact number, state, pin code and joining date. I am submitting the data-analytics action plan below on Internshala before the 23 December deadline and can complete registration, a short course (e.g. Adobe Express Basics) and the certificate form immediately on confirmation of the personal details to use. From the public catalogue, the learning experience appears beginner-friendly, self-paced, certificate-oriented and designed for mobile learners — strengths I would measure rather than assume (see below).

## 2. Relevant data, sources and collection methods
- **Learner funnel:** impressions, landing-page visits, registrations, course starts, lesson completions, quiz attempts/scores, course completions, certificates issued/downloaded — from website/app analytics (GA4 / Firebase), LMS database and certificate service logs.
- **Learner profile (consented, minimised):** age band, state/district, language, institution type, device, referral channel — registration form + UTM parameters; store aggregated, not unnecessary personal data.
- **Engagement:** session length, return visits, drop-off lesson, time-to-complete, reminder opens/clicks — product analytics events with a defined event taxonomy.
- **Quality/outcomes:** pre/post skill confidence, satisfaction (NPS/CSAT), employability follow-up at 30/90 days — short in-app surveys and sampled follow-up calls/WhatsApp with consent.
- **Campaign data:** spend, reach, clicks, cost per registration/completion by channel and partner institution — ad platforms, partner reports, CRM.
Methods: event tracking plan, UTM discipline, unique learner ID joining funnel stages, data-quality checks (duplicates, missing states, invalid pin codes), weekly cohort extracts to a warehouse/sheet, privacy by design.

## 3. Using analytics to maximise outreach and participation
Segment by state, language, institution and channel; find where cost per *completion* (not just registration) is lowest and shift outreach there. Use funnel conversion by channel to fix weak landing pages, A/B test headlines/course order/reminder timing, send targeted nudges to learners stalled at a lesson, promote short starter courses to new cohorts, partner with institutions showing high completion, and schedule campaigns around academic calendars. Report reach → registration → start → completion, so growth is judged on certified learners, not vanity registrations.

## 4. Identifying gaps: registrations → completions → certifications
Build a cohort funnel with conversion % and median days at each stage, sliced by course, device, language, state and channel. Diagnose: registered-not-started (onboarding/reminder problem), started-not-completed (difficulty, length, language, connectivity), completed-not-certified (certificate download/eligibility friction). Use drop-off lesson analysis, quiz failure points and survival curves; interview/survey a sample of drop-offs. Interventions: one-click resume, WhatsApp/email reminders, shorter modules, Hindi/regional content, offline/low-bandwidth support, certificate helpdesk, and re-engagement of near-completers. Track success rate = certificates / registrations and certificates / starters, with targets per cohort.

## 5. Dashboards, visualisations, reports and tools
- **Executive dashboard:** KPI cards (registrations, starters, completions, certificates, conversion %, cost per certificate), trend lines, India state choropleth, funnel chart.
- **Operations dashboard:** course leaderboard, drop-off lessons, channel ROI, institution performance, reminder effectiveness, data-quality flags.
- **Reports:** weekly one-page insight note (what changed, why, action), monthly cohort report, campaign post-mortems.
Tools: Excel/Google Sheets for cleaning, SQL for extraction, Python (pandas) for cohort/funnel analysis, Power BI or Looker Studio for dashboards, GA4/Firebase for product events. A small reproducible Python funnel example is in `analysis.py` using synthetic data only.

## Conclusion
Skill for All's free, mobile, certificate-led model can scale nationally; analytics should optimise the full funnel to certified, employable learners, with equity cuts (gender, state, language, device) so growth does not leave behind the learners the initiative exists to serve.
