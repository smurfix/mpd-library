"""Open files of MPD's music directory without following a link out of it."""

from __future__ import annotations

import os

from music_assistant_models.errors import MediaNotFoundError

from music_assistant.helpers.security import is_safe_path, real_path_of_fd

from .constants import TRANSLATION_OWNER


def open_inside_folder(real_folder: str, path: str, flags: int = os.O_RDONLY) -> int:
    """
    Open a path like os.open, if it really lies inside a folder. NOT async friendly.

    The check runs on the file that was opened, so reading through the returned descriptor
    reads that file, also when the path changes afterwards. The caller closes it.

    :param real_folder: The folder, with its symlinks resolved.
    :param path: The absolute path to open.
    :param flags: The flags for os.open, e.g. with os.O_DIRECTORY to list a folder.
    :raises MediaNotFoundError: If the path lies outside the folder.
    """
    try:
        fd = os.open(path, flags)
    except OSError:
        # a path leading outside is refused as such, also when its target can not be opened
        if not is_safe_path(os.path.realpath(path), real_folder):
            raise _outside_folder_error(path) from None
        raise
    try:
        inside = is_safe_path(real_path_of_fd(fd), real_folder)
    except BaseException:
        os.close(fd)
        raise
    if not inside:
        os.close(fd)
        raise _outside_folder_error(path)
    return fd


def _outside_folder_error(path: str) -> MediaNotFoundError:
    """
    Return the error for a path that is refused because it lies outside the music directory.

    :param path: The path as requested; never where a symlink in it leads.
    """
    return MediaNotFoundError(
        f"{path} lies outside the music directory",
        translation_key="path_outside_folder",
        translation_owner=TRANSLATION_OWNER,
        translation_args=[path],
    )
