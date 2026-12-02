---
name: blocking-map
description: Describe cinematic blocking and continuity, or write an illustrated planning-map prompt when requested.
---

# Blocking Map

For text staging, describe each subject’s start, facing and relevant crop. Name the trigger, path and endpoint in action order. Anchor “left” or “right” to the screen, actor or set when the distinction matters. Keep the camera’s movement separate from the subject’s. Return the direction in chat.

For a requested illustrated map, write a diagram prompt that keeps the source frame’s viewpoint, scale, crop, poses and furniture. Use distinct muted outlines on a plain background, with labels and the color key outside the drawing. Keep a cropped figure cropped. Place props relative to the body or set where that relationship matters. Match the source image role to the selected tool. A saved drawing can carry a versioned planning tag such as `@staging_ATLAS_dock_s07_v1`.

Use text to transfer the geometry into a video prompt. Keep the planning drawing, tag, outline colors and all derivatives out of video conditioning, even after selection. Independently authored production stills and blockouts have their own approved roles under the [production policy](../../contracts/production-policy.md). If a take picks up unwanted grid lines or wardrobe colors, inspect its actual references and correct the input or text that introduced them.

For a continuation, carry the previous final positions, crop, facing, light and wardrobe into the new opening. A previous frame may serve as a production input when the selected operation and [video-to-video contract](../../contracts/video-to-video-inputs.md) support its use.
