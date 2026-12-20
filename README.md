# MPD Library for Music Assistant

A music source for [Music Assistant](https://music-assistant.io): the music library and the
stored playlists of an [MPD](https://www.musicpd.org/) (Music Player Daemon) server, playable on
any player Music Assistant has.

MPD has already read the tags of its songs, so this source reads none of the files to build the
library. Over NFS or SMB that is a lot quicker than scanning the folder with the Local files
source, and the library holds what MPD shows.

This is a community provider. The Music Assistant project does not review, test or support it;
ask for help in the [issues of this repository](https://github.com/smurfix/mpd-library/issues).

## What it needs

- MPD 0.21 or newer, reachable from Music Assistant over TCP (port 6600 by default) or through
  its unix socket on the same machine.
- If MPD has a password: one with the `read` permission. To create, extend, reorder and shorten
  stored playlists from Music Assistant, it also needs `control`.
- The audio files. MPD has no command that hands out the audio of a song, so Music Assistant
  reads them from MPD's music directory, in one of two ways:
  - **as a folder**: the music directory itself, on the same machine, or a mount of it. It must be
    in a storage location of the server that music sources may use;
  - **from a web server** that serves the music directory, such as `http://nas.local/music/`.
    Any static file server does.

## Installing and setting up

1. As an administrator of your Music Assistant server, enable the community catalog in the
   Marketplace and install **MPD Library** from it.
2. Add it under Settings > Music sources. Give the address of MPD (a host name or IP address
   with its port, or the path of its unix socket such as `/run/mpd/socket`) and its password, if
   it has one.
3. Choose how Music Assistant reads the audio files, and give the folder or the base URL. On the
   unix socket MPD tells its music directory, which fills in the folder.

The setup checks the choice with a song from MPD's database: it must be readable below the
folder, or fetchable below the base URL.

You can add more than one MPD server, each as a source of its own.

## How it works

- **Albums** are grouped by album artist (or else the first artist) and album name, as MPD
  clients group them, not by folder.
- **Changes** reach Music Assistant on their own: when MPD reports that its database or a stored
  playlist changed, the source syncs that part of the library 30 seconds later, so a running MPD
  update can settle first.
- **Changed tags** of a song replace the stored ones only on a Music Assistant server that lets a
  source replace a track it changed. On an older server, a song keeps its first title, artists
  and album in the library until it is removed from MPD and added again.
- **Pictures** come from MPD: the cover file of an album's folder, else the picture embedded in
  a song.
- **Folders** of the music directory can be browsed.
- **Removing a playlist** from the library does not delete it on MPD.
- **Audio analysis**: Music Assistant does not analyse these tracks in the background, as it
  does for Local files tracks.

## Development

The provider is in `mpd_library/`. How it works inside is in
[`mpd_library/README.md`](mpd_library/README.md).

With [uv](https://docs.astral.sh/uv/), ffmpeg 8 or newer and MPD installed:

```sh
uv sync
uv run pytest
scripts/run.sh   # a Music Assistant server on http://localhost:8095 that loads this provider
```

The tests start a real MPD for each test, on a small music directory that ffmpeg makes. Without
MPD or ffmpeg they are skipped, except in CI, which installs both. Lint, type check and spelling
run with `uv run pre-commit run --all-files`, and on every commit once
`uv run pre-commit install` has run. The development container under `.devcontainer` has
everything.

The server version this provider is developed against is the `music-assistant` line in
`pyproject.toml`; `uv run python scripts/server_pin.py <version>` and then `uv lock` move it.

## Licence

Apache-2.0, like Music Assistant.
