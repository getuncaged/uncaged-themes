# Contributing a theme

Thanks for adding to the gallery! Community themes live in
[`themes/community/`](themes/community/). Submitting one is a single-file pull
request.

## The easy way — from Uncaged

1. In Uncaged, open **Settings → Create your own custom theme**.
2. Design your theme (colors, gradients, background image, transparency) with the
   live preview.
3. Click **Share theme**. Uncaged writes the `.yaml` and opens a pre-filled pull
   request against this repo in your browser. Review it and submit.

That's it — the steps below are only needed if you're writing YAML by hand.

## The manual way

1. **Fork** this repo and create a branch.
2. **Copy the template:** duplicate
   [`themes/community/_template.yaml`](themes/community/_template.yaml) into
   `themes/community/your-theme-name.yaml`.
   - Use a **kebab-case** file name: `tokyo-rain.yaml`, not `Tokyo Rain.yaml`.
   - Set a human-readable `name:` inside the file (`Tokyo Rain`).
3. **Edit the colors.** Every color is an `#rrggbb` hex string. `background`,
   `accent`, and `cursor` may also be gradients. See
   [`schema/theme.schema.json`](schema/theme.schema.json) for the full field
   reference.
4. **Background images** (optional): drop the image next to your `.yaml` and
   reference it with a relative path:
   ```yaml
   background_image:
     path: ./tokyo-rain.png
     opacity: 40
   ```
   Keep images reasonably sized (< 2 MB) and make sure you have the right to
   share them.
5. **Open a pull request** into `main`.

## index.json is generated

`index.json` is what the app fetches to populate its in-app theme gallery. It is built from the
theme files by `scripts/build_index.py` — don't edit it by hand. If you add or change a theme,
regenerate it and commit the result:

```sh
python3 scripts/build_index.py
```

CI checks that the committed index matches the themes beside it, so a pull request that forgets
this step will fail rather than ship a gallery that can't see the new theme.

## Guidelines

- **One theme per PR** (plus its background image, if any). It keeps review quick.
- **Only edit `themes/community/`.** System themes are maintained by the Uncaged
  team and mirror what ships in the app.
- **Pick a unique name.** Check `themes/` for collisions first.
- **Readable is required, pretty is encouraged.** Aim for legible contrast
  between `foreground` and `background`, and distinct ANSI colors.
- **License.** By contributing you agree to release your theme under this repo's
  [MIT License](LICENSE). Only submit colors/artwork you have the right to share.

## Checklist

- [ ] File is in `themes/community/` and named in kebab-case.
- [ ] `name:`, `background`, `foreground`, `accent`, `details`, and
      `terminal_colors` (normal + bright) are all present.
- [ ] All colors are `#rrggbb` hex.
- [ ] Any `background_image` file is included and reasonably sized.
- [ ] It looks good — attach a screenshot in the PR description if you can.
