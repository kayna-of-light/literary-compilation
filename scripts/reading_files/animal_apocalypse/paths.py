"""Paths for the Animal Apocalypse reading-file scripts.

ROOT is this folder (committed code, committed data, the committed readings).
WORK holds downloaded and generated files that are not committed (Swedenborg texts and
indexes, the Dillmann chapter files, the built reading.yaml). Set READING_WORK to use
another folder; by default it is ./work next to this file (git-ignored).
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__)) + '/'
WORK = os.environ.get('READING_WORK', ROOT + 'work/')
if not WORK.endswith('/'):
    WORK += '/'
REPO = os.path.abspath(ROOT + '../../..') + '/'
TARGET = REPO + 'research/animal-apocalypse-in-correspondence/reading.yaml'
