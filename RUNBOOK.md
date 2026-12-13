# RUNBOOK: GrepX Academy weekly content run

Executed by the Claude scheduled task every Sunday 18:00 IST. Source of the full system design: project doc `GrepX-Academy-Social-Automation-Guide.md` v1.1.

## Fixed IDs
- Facebook Page: GrepX Academy, `1014847168381956` (Zapier connection growwithgrepx@gmail.com)
- Zapier Table `gx_posts`: `01M9Q3H3YYR55MHJ15ATSHAN0K` (fields f1 post_id, f2 date, f3 school, f4 pillar, f5 caption_fb, f6 wa_link, f7 status, f8 fb_draft_result, f9 image_url)
- Image URL: `https://raw.githubusercontent.com/grepx-support/grepx-academy-assets/main/img/<year>/<CODE>.jpg`
- WhatsApp: +91 820 888 4744, link `https://wa.me/918208884744?text=Hi%2C%20I%20saw%20post%20<CODE>`

- Daily check Zap workflow: `01a26e96-b37c-7962-afcd-2a8bb4a91181` (09:00 IST, emails growwithgrepx@gmail.com only on issues). Its site fact list lives in `lib/config.ts` of that workflow: update it when the site changes on purpose.

## Scope rules
- Write only to this repo. Never commit student data, names, photos or marks.
- Never publish. Only create Facebook drafts. The founder schedules or deletes them in Meta Business Suite.

## Weekly run (Sunday)
1. Fetch https://academy.grepx.co.in/ . Record fees, trial, course count, formats. If fetch fails twice: no price or offer content this week; swap Friday offer posts to a non-offer pillar.
2. Reconcile last week: for each `gx_posts` record with status `fb_draft*`, check the Page's posts. Published: set `published`. Missing after its date: set `declined`.
3. Read `specs/` for the last 60 days. Collect used `topic_key` values. Never repeat one within 45 days.
4. Target week = the Monday to Friday after the run date. If `specs/` already holds codes for that week, skip steps 4 to 9 (no duplicates) and go to step 10. Otherwise plan it: one post per school per day using the pillar grid below. Codes `GXT-MMDD`, `GXA-MMDD`.
5. Write `specs/<CODE>.json` per post (see Content rules). Pick the template that makes the idea visual: `steps`, `quiz`, `split`, `offer`. Do not use the same template on consecutive days for one school.
6. Run checks (below). Fix up to 2 times. Still failing: drop that post and note it in the run summary.
7. `python -m render.cli specs/<new codes>.json`. Look at every image (view the JPG). Fix overflow or clipping.
8. Commit `specs/` and `img/`, push to `main`. Confirm each raw URL returns 200.
9. For each post: Zapier Facebook Pages "Create Page Post as Draft" (page above, `source` = raw URL, `message` = caption). Then Zapier Tables create record with the draft ID, status `fb_draft_photo`, date as ISO `YYYY-MM-DDT07:00:00+05:30`.
10. Update `ROADMAP.md` only if templates or process changed. End with a 5-line summary: drafts made, dropped posts, facts changed, last week published/declined counts, one improvement for next week.

## Pillar grid
| Day | T (School of Technology) | A (School of Academics) |
|-----|--------------------------|-------------------------|
| Mon | Skill explainer | Parent tip |
| Tue | Build breakdown | Concept of the week (grade tagged) |
| Wed | Career clarity | How live 1-on-1 works |
| Thu | Inside the academy (toolkit, events) | Python and AI basics for kids |
| Fri | Course spotlight (offer, prices from today's fetch) | Free trial class (offer) |

## Content rules: visual first
- The image teaches one idea in under 5 seconds. Headline 2 lines, max 16 characters each. Subline max 45 characters, or none.
- Every word earns its place. No filler, no hype words, no exclamation marks, no dashes as punctuation.
- Educate first, then one quiet GrepX line, then the WhatsApp CTA. The USP line uses only site facts: live instructor-led cohorts, real projects, Academy Toolkit (Git, Docker, CI/CD, AI tools), HacKronyX and CodeX hackathons, live 1-on-1 or small group, CBSE and ICSE aligned, free 45-min trial, Nagpur centre open every day.
- Caption max 60 words. T: English first, one Marathi line. A: Marathi first, then English.
- Quiz answers go in the caption, never on the still image.

## Checks (all must pass)
1. Facts match today's site fetch. Prices only from today's fetch.
2. No job, salary, rank, marks or admission claims. No "guarantee", "100%", "job-ready", "best", "No.1", faculty credentials, refunds, fake urgency, or affiliation wording ("aligned" only).
3. `topic_key` unused in 45 days; headline never reused.
4. Lengths within the content rules; nothing clipped on the image.
5. No personal data. No testimonials.
6. Code unique; WhatsApp link carries the code.
