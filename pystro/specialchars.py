#!/usr/bin/env python
# -*- coding: utf-8 -*-

from unicodedata import combining, normalize

def noncombining(u):
    """
    >>> normalize('NFKD', 'ä'.decode('UTF-8'))
    u'a\u0308'
    >>> noncombining(u'a')
    True
    >>> noncombining(u'\u0308')
    False
    """
    return not combining(u)

# Letters whose marks NFKD normalization does not split off
UNDECOMPOSABLE = {
    ord(u'Ø'): u'O', ord(u'ø'): u'o',
    ord(u'Đ'): u'D', ord(u'đ'): u'd',
    ord(u'Ħ'): u'H', ord(u'ħ'): u'h',
    ord(u'ı'): u'i',
    ord(u'Ł'): u'L', ord(u'ł'): u'l',
    ord(u'Ŧ'): u'T', ord(u'ŧ'): u't',
}

def remove_diacritics(s, encoding='UTF-8'):
    """
    >>> remove_diacritics('áÖèůçŷṫŠ')
    'aOeucytS'
    >>> remove_diacritics('áÖèůçŷṫŠ'.decode('UTF-8'))
    u'aOeucytS'
    >>> remove_diacritics('ØøĐđĦħıŁłŦŧǿ')
    'OoDdHhiLlTto'
    >>> remove_diacritics('Nørgård Lutosławski'.decode('UTF-8'))
    u'Norgard Lutoslawski'
    """
    if isinstance(s, unicode):
        return filter(noncombining,
                      normalize('NFKD', s)).translate(UNDECOMPOSABLE)
    else:
        return remove_diacritics(s.decode(encoding)).encode(encoding)

if __name__ == '__main__':
    from doctest import testmod
    testmod()
