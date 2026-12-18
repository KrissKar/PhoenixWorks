# PhoenixWorks

All of my Dalamud plugins for Final Fantasy XIV, from one link.

## Install

1. In game, type `/xlsettings` and open the **Experimental** tab.
2. Under **Custom Plugin Repositories**, paste this link and press **+**:

   ```
   https://raw.githubusercontent.com/KrissKar/PhoenixWorks/main/repo.json
   ```

3. Click **Save and Close**, then open `/xlplugins` and search for the plugin.

New plugins and updates show up there on their own.

## Plugins

- **Furigana Reader**: furigana over the game's Japanese text, word meanings on hover and a JLPT kanji list. [Source](https://github.com/KrissKar/FuriganaReader)
- **FineMotion** (beta): skirts and dresses that swing and drape with physics, and leg IK that plants your feet on steps and ledges. Open it with `/finemotion`.

## Releasing (for me)

1. Build the plugin in Release.
2. Create a release here tagged `<Plugin>-v<version>` (for example `FineMotion-v0.1.0`) and attach `latest.zip`.
   Mark it as a pre-release to send it to testing users only.
3. The workflow updates `repo.json` by itself and deletes that plugin's older releases, keeping the newest three.
