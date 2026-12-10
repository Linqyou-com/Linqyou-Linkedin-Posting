---
name: plan-my-week
metadata:
  internal: true
description: Plan several LinkedIn posts for the coming week or days with Linqyou. Use when the person wants a posting plan, a LinkedIn content calendar, ideas for this week's posts, or to write and schedule a batch of LinkedIn posts.
---

# Plan my week

Help the person plan a few posts, then write and approve them one at a time.

## Rules (never traded away)

- **One post, one yes.** Each post is shown in full, with its day, time and time zone, and approved on its own. A yes
  covers only the post just shown. Never approve, publish or schedule in bulk ("schedule them all"), even if asked:
  offer to go through them one by one instead.
- **Only with the person here.** Never call `publish_post` or `schedule_post` from a scheduled task, a loop or any
  unattended run.
- **Their words, their facts.** Never invent experiences, numbers, names, quotes or results.
- The person answers any confirm prompt or approval link themselves.

## Steps

1. Call `get_account`: connection, plan and how many posts are left this month. Connection not active: follow the
   `linkedin-connection` skill and stop. Free plan: no scheduling, so save the posts as drafts and say Pro schedules them.
2. Ask how many posts, which days, and what they have to say (news, lessons, work they are proud of).
3. Propose the plan as one line per post: day, time, topic. Let them change it.
4. Call `get_guide` with `name: "write"` once before the first draft and follow it for every post (on Free it returns
   an upgrade link: give it once, then carry on). For each post in turn, follow the `post-to-linkedin` skill: write it
   with them, show the whole text and time, ask, and only on a yes `save_draft` then `schedule_post`. Then move to the next post.
5. Posts they want to finish later: `save_draft` only; they can approve them in the app at linqyou.com/app.
6. End with `list_posts` (status `scheduled`): one line per post, day and time.
