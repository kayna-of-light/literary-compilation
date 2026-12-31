"""Paths for the Book of the Luminaries (1 Enoch 72-82) reading-file scripts.

ROOT is this folder (committed code, committed data). WORK holds downloaded and generated
files that are not committed (the Dillmann chapter files, the built reading.yaml, later the
Swedenborg texts). Set READING_WORK to use another folder; by default it is ./work next to
this file (git-ignored). ETH_XML is the Beta masahaeft TEI file of 1 Enoch, which is already
committed with the Animal Apocalypse scripts and is shared, not copied.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__)) + '/'
WORK = os.environ.get('READING_WORK', ROOT + 'work/')
if not WORK.endswith('/'):
    WORK += '/'
REPO = os.path.abspath(ROOT + '../../..') + '/'
ETH_XML = REPO + 'scripts/reading_files/animal_apocalypse/sources/LIT1340EnochE.xml'
TARGET = REPO + 'research/book-of-the-luminaries-in-correspondence/reading.yaml'
CHAPTERS = range(72, 83)
