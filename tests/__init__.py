"""
Tests of the provider in this repository.

The provider is imported as ``music_assistant.providers.mpd_library``, as the server imports a
community provider in a folder named after its domain.
"""

from pathlib import Path

from music_assistant import providers

# the domain of the provider, which names its folder
DOMAIN = "mpd_library"
REPOSITORY = Path(__file__).parents[1]

# the server adds this folder when it loads the provider; the tests of its modules import them
# before any server runs
if str(REPOSITORY) not in providers.__path__:
    providers.__path__.append(str(REPOSITORY))
