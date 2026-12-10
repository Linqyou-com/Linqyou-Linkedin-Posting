---
name: make-post-media
metadata:
  internal: true
description: Make the images for a LinkedIn post with Linqyou, in the person's own style, drawn in code (Pillow), never with an image generation model, one image or a set of several, and add them to the post. Use when someone asks for an image, graphic, visual, quote card or chart image for a LinkedIn post. For a slide deck or carousel use make-carousel; for a checklist or one-pager PDF use make-document. Video is not offered.
---

# Make images for a post

1. Call `get_guide` with `name: "media"` first, and follow it. It lists its parts (`style`, `specs`, `layout`, `brand`,
   `render.py`); fetch a part with `part` when the guide says so. Settle the person's style once (`style`) and reuse it.
2. The renderer is next to this file: `render.py` in this skill's folder. Copy it next to the `spec.json` you write and run
   `python3 render.py spec.json`. A `fonts/` folder beside it with `sans.ttf`, `sans-bold.ttf`, `serif.ttf` and
   `serif-bold.ttf` overrides the system fonts.
3. Put the images on the post: with a shell, `request_image_upload` for each image, upload with `curl -T`, then
   `list_post_media`; without one, the person adds the files on the post's page on linqyou.com.
4. If `get_guide` says the guides are part of Pro: give its link once, in one line.

## Rules (with or without the guide)

- Everything is drawn in code. Never an image model, never a realistic picture of a real person, never another brand's
  look or a logo you were not given.
- Every word and figure on an image comes from the post or the person; a figure carries its period and source.
- Changing the images voids an approval: add them before the person approves. Never publish because the images are done.
