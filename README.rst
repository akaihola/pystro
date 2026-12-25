=================================================
 pystro -- a Python string manipulation library
=================================================

``remove_diacritics()`` removes accents and other marks from letters.
It accepts both UTF-8 byte strings and Unicode strings::

    >>> from pystro.specialchars import remove_diacritics
    >>> remove_diacritics('Dvořák')
    'Dvorak'

``filtered_join()`` joins strings and ``filtered_split()`` splits a
string.  Both drop empty and blank parts::

    >>> from pystro.itertools import filtered_join, filtered_split
    >>> filtered_join(', ', 'Only', '', 'three', ' ', 'items')
    'Only, three, items'
    >>> filtered_split(',', 'A  , , B,C,')
    ['A', 'B', 'C']

Update 2026-12-25
=================

pystro has not been maintained since 2009.  It runs on Python 2 only
and is not on PyPI.

Version 1.2.1 fixes ``remove_diacritics()`` for the letters with a
stroke Ø, Đ (D with stroke), Ħ, Ł and Ŧ, and for the dotless ı.
Unicode normalization does not split these into a letter and a mark.
Version 1.2.0 turned "Nørgård" into "Nørgard", so code that kept only
the letters a–z split the name into "n" and "rgard"::

    >>> remove_diacritics('Nørgård Lutosławski')
    'Norgard Lutoslawski'

The fix changes the results for words with these letters.  The Turkish
letters ı and i now become the same letter.  Check any initials, codes
or search keys made from them before upgrading.

Known limits:

- Rarer letters with a stroke, such as ƀ, ǥ and ƶ, are kept.
- Æ, Œ, ß, Þ and Ð (eth) are letters of their own, not letters with
  marks, so ``remove_diacritics()`` keeps them.
- With a custom ``filt`` function, ``filtered_join()`` and
  ``filtered_split()`` keep blank parts.

Alternatives:

- The standard library alone does most of this: apply
  ``unicodedata.normalize('NFKD', s)``, then drop each character ``c``
  for which ``unicodedata.combining(c)`` is true.  That keeps ø, ł and
  the other letters above, so add a ``translate()`` table for them, as
  pystro does.
- `text-unidecode`_ (Artistic License or GPL, Python 2.7 and 3),
  `Unidecode`_ (GPLv2+, Python 3.7+) and `anyascii`_ (ISC, Python 3.3+)
  turn text in any script into ASCII.  All three also turn "Sæverud
  Strauß" into "Saeverud Strauss".
- Instead of ``filtered_join()``, use a generator expression:
  ``', '.join(s.strip() for s in items if s and s.strip())``.

.. _text-unidecode: https://pypi.org/project/text-unidecode/
.. _Unidecode: https://pypi.org/project/Unidecode/
.. _anyascii: https://pypi.org/project/anyascii/
