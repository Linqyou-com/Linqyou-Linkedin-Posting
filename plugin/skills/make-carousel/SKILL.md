---
name: make-carousel
metadata:
  internal: true
description: Make a LinkedIn slide deck (carousel) in the person's own style with Linqyou, drawn in code (Pillow) as one PDF for a LinkedIn document post, and attach it to the post. Use when someone asks for a carousel, slide deck, slides, swipe post or PDF post for LinkedIn.
---

# Make a slide deck for a post

1. Call `get_guide` with `name: "carousel"` first, and follow it. It sends you to the media guide's `style` part to
   settle the person's look once, and lists its own part (`slides`); fetch a part with `part` when the guide says so.
2. The renderer is `render.py` in the plugin's `make-post-media` skill folder (`../make-post-media/render.py` from this
   skill's folder); if it is not there, fetch it with `get_guide` `name: "media"`, `part: "render.py"`. Copy it next to
   the `spec.json` you write (with `"output": "pdf"`) and run `python3 render.py spec.json`.
3. Put the PDF on the post: with a shell, `request_document_upload` with the `postId` and a `title`, upload with
   `curl -T`, then `list_post_media`; without one, the person adds the PDF on the post's page on linqyou.com.
4. If `get_guide` says the guides are part of Pro: give its link once, in one line. Document posts themselves are on
   every plan.

## Rules (with or without the guide)

- The person's own style and material only: never another brand's look, a logo you were not given, a generated photo or
  a realistic picture of a real person.
- The cover states the point plainly; one idea per slide; the closing slide sums up and asks for nothing (no "follow
  for more").
- Every word and figure comes from the post or the person; a figure carries its period and source.
- Attaching the PDF voids an approval: attach it before the person approves. Never publish because the deck is done.
