# The song on repeat — make.fun entry

[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/AARenor/mf_u_mellow_orca_60_1687_the_song_1_0929/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/AARenor/mf_u_mellow_orca_60_1687_the_song_1_0929/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

This repository is a single make.fun bounty entry: one short line about the
song that stayed on repeat in my headphones the longest. main.py writes that
line to a file named entry.txt, and that file is the entire entry.

## How to run

Python 3.13, standard library only, no network access:

    MAKEFUN_OUTPUT_DIR=out python3 main.py

The output directory is read from MAKEFUN_OUTPUT_DIR when it is set, then from
OUTPUT_DIR when that is set, and defaults to /output otherwise. The directory
is created when missing. The program prints the character count of the entry
text to stderr and asserts the text is between 1 and 280 characters long.

## What to expect in out/entry.txt

Running the command above produces out/entry.txt containing the entry line
encoded as UTF-8. The file has no trailing newline: it ends immediately after
the final character of the line, so the byte count of the file is exactly the
UTF-8 byte length of the text. Because the line contains a few non-ASCII
punctuation marks, the byte count is slightly larger than the character count
printed to stderr.

## License

MIT. See LICENSE.
