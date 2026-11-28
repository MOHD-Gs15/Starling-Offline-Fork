# Starling Offline Fork

This fork applies the mechanism of MOHD-Gs15's
[Horizon Offline Launcher](https://github.com/MOHD-Gs15/Horizon-Offline-Launcher) to
Starling: the game plays offline, with no Microsoft sign-in offered anywhere and no
account of any kind needed.

## What the fork changes

| Where | Before | After |
| --- | --- | --- |
| First-start setup (`game/starling/setup`) | Sign in with Microsoft, Ely.by, Play offline (behind an "Are you sure?" nag), or import | **Play offline** first (the name form straight away, no nag) or import prepared files |
| Title screen account button (`title/account.rs`) | Add: Microsoft / Ely.by / Offline | Add: **Offline** only; saved profiles, switching and skins unchanged |
| Launcher account page (`ha_launcher/login.rs`) | Microsoft / Ely.by / Offline / Saved accounts cards | **Offline** and **Saved accounts** cards only |
| Update check (`game/update_offer.rs`) | Looks for a newer Starling release on GitHub | Disabled: an upstream release can never replace the fork (Android refuses another signature) and can't bring the account requirement back |

Everything the offline path needs was already in Starling and is kept as it is:

- `accounts::download_files()` fetches the official files of the version Starling plays
  from Mojang's servers **without a sign-in** ("after a sign-in, or for a player who
  chose to play offline", `crates/horizon-client/src/accounts.rs`), each file checked
  against its hash.
- `starling_account::Accounts::add_offline` keeps offline names under the vanilla rules
  (3 to 16 letters, digits or `_`), the same rules MOHD-Gs15's launcher validates with.
- Offline play covers singleplayer, LAN and offline-mode servers, with a skin PNG per
  profile (Options > Skin Customization).
- Importing prepared resources (`.starling`, from a computer running `horizon-prepare`)
  works with no download at all.

## Turning the sign-in back on

The sign-in code is kept, only its entry points are off:

- `game/starling/setup/mod.rs`: `OFFERS_SIGN_IN = true` in `buttons()` puts Microsoft
  and Ely.by back on the setup's start card.
- `ha_launcher/login.rs`: `OFFERS_SIGN_IN = true` puts the Microsoft and Ely.by cards back.
- `title/account.rs`: the Add page's Microsoft (id 60) and Ely.by (id 76) buttons.
- `game/starling/update_offer.rs`: `OFFERS_UPDATES = true` looks for releases again; add
  a repository's `owner/repository` to `starling_releases::REPOSITORIES` to follow it.

## Building the APK

The same build as upstream Starling (see the README's *Build from source* and
`packaging/android/build_apk.py`'s header): the Android SDK and NDK the script pins, a
JDK (currently 25), `cargo-ndk` and Rust's Android targets, then

```sh
python3 packaging/android/build_apk.py                # arm64-v8a by default
python3 packaging/android/build_apk.py --abi arm64-v8a --install
```

Every push also builds APKs in GitHub Actions (`android.yml`), each ABI its own artifact.

## First start, offline

1. Install the APK and open it.
2. On *Set up Starling*, tap **Play offline**, type a player name (3 to 16 letters,
   digits or `_`), and tap **Use profile**.
3. Starling downloads the game's files from Mojang and prepares them on the phone
   (about 1.5 GB, a few minutes; fishing while it works).
4. Play. The name and its skin live in the profiles list on the title screen's account
   button; worlds, packs and screenshots are in the `Starling` folder on the phone.
