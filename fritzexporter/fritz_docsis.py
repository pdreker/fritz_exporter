"""DOCSIS cable channel data collection from the Fritz!Box web interface.

The TR-064 API does not expose DOCSIS channel statistics on AVM cable boxes.
They are available from an internal page the Fritz!Box web UI itself uses
(``data.lua?page=docInfo``). The generic web login and the ``data.lua``/REST
fetching are implemented in :mod:`fritzexporter.fritz_webui` (which is
technology-agnostic); this module holds only the DOCSIS-specific page name,
the normalized channel types and the response parser.

The endpoint and JSON structure were reverse-engineered from the Fritz!Box
web UI and cross-checked against the ``fritzbox-cable-api`` project and the
neobiker.de / dc8wan.de shell scripts.
"""

from __future__ import annotations

import re
from typing import Final, TypedDict

from fritzexporter.reply import DataError, Issues, Reply

__all__ = [
    "DOC_INFO_PAGE",
    "DocsisData",
    "DownstreamChannel",
    "UpstreamChannel",
    "parse_docsis_response",
]

#: The ``data.lua`` page that carries the DOCSIS channel statistics.
DOC_INFO_PAGE: Final[str] = "docInfo"


class DownstreamChannel(TypedDict):
    """Normalized DOCSIS downstream channel."""

    channel_id: int
    standard: str
    modulation: str | None
    modulation_order: int | None
    frequency: str | None
    power_dbmv: float | None
    mer_db: float | None
    mse_db: float | None
    corrected_errors: int | None
    uncorrected_errors: int | None
    latency_ms: float | None
    fft: str | None


class UpstreamChannel(TypedDict):
    """Normalized DOCSIS upstream channel."""

    channel_id: int
    standard: str
    modulation: str | None
    modulation_order: int | None
    frequency: str | None
    power_dbmv: float | None


class DocsisData(TypedDict):
    """Normalized DOCSIS channel data."""

    ready_state: str
    downstream: list[DownstreamChannel]
    upstream: list[UpstreamChannel]


def _channels(section: Reply | None, issues: Issues) -> list[tuple[str, Reply]]:
    """The channels of a ``channelDs``/``channelUs`` section with their standard."""
    if section is None:
        return []
    return [
        (standard, channel)
        for standard, key in (("DOCSIS 3.1", "docsis31"), ("DOCSIS 3.0", "docsis30"))
        for _, channel in issues.objects(section, key)
    ]


#: A QAM modulation as the box names it ("256QAM"); the number is the order.
_QAM: Final = re.compile(r"(\d+)-?QAM", re.IGNORECASE)

#: Modulations named otherwise, with their order. QPSK is 4-QAM.
_NAMED_ORDERS: Final[dict[str, int]] = {"QPSK": 4}

#: The smallest QAM constellation; every order is a power of two from here.
_MIN_QAM_ORDER: Final = 4


def _modulation_order(modulation: str | None, what: str) -> int | None:
    """The order of a modulation (constellation points): 256 for "256QAM", 4 for "QPSK".

    ``None`` if absent; a name that is no known modulation raises :class:`DataError`,
    so the channel exports no order rather than a made-up one.
    """
    if not modulation:
        return None
    name = modulation.strip()
    if name.upper() in _NAMED_ORDERS:
        return _NAMED_ORDERS[name.upper()]
    match = _QAM.fullmatch(name)
    order = int(match.group(1)) if match else 0
    if order < _MIN_QAM_ORDER or order & (order - 1):
        msg = f"{what}: expected a QAM modulation such as 256QAM or QPSK"
        raise DataError(msg)
    return order


def _upstream(ch: Reply, standard: str, issues: Issues) -> UpstreamChannel:
    modulation = issues.text(ch, "modulation", "")
    return {
        # Every metric of a channel carries its id, so it is read strictly.
        "channel_id": ch.integer("channelID"),
        "standard": standard,
        "modulation": modulation,
        "modulation_order": issues.value(
            lambda: _modulation_order(modulation, ch.where("modulation"))
        ),
        "frequency": issues.text(ch, "frequency", ""),
        "power_dbmv": issues.opt_num(ch, "powerLevel"),
    }


def _downstream(ch: Reply, standard: str, issues: Issues) -> DownstreamChannel:
    """The upstream fields plus the downstream quality fields."""
    return {
        **_upstream(ch, standard, issues),
        "mer_db": issues.opt_num(ch, "mer"),
        "mse_db": issues.opt_num(ch, "mse"),
        "corrected_errors": issues.opt_integer(ch, "corrErrors"),
        "uncorrected_errors": issues.opt_integer(ch, "nonCorrErrors"),
        "latency_ms": issues.opt_num(ch, "latency"),
        "fft": issues.text(ch, "fft", ""),
    }


def parse_docsis_response(raw: object, issues: Issues) -> DocsisData:
    """Parse the raw data.lua?page=docInfo JSON into a normalized structure.

    Returns a :class:`DocsisData` with ``ready_state``, ``downstream`` and
    ``upstream`` lists of channel dicts. Downstream channels carry the quality
    fields (MER/MSE, errors, latency); upstream channels carry
    power/modulation/frequency. Both carry the modulation also as its order
    (``modulation_order``: 256 for "256QAM").

    Empty values become ``None``. A defective value also becomes ``None`` and a
    channel with a missing or defective id is left out, both recorded in
    ``issues``; data of the wrong shape, or without ``data``, raises
    :class:`~fritzexporter.reply.DataError`.
    """
    inner = Reply(raw, "docInfo").require_key("data").opt_obj("data") or Reply({}, "docInfo data")
    result: DocsisData = {
        "ready_state": issues.text(inner, "readyState", "unknown") or "unknown",
        "downstream": [],
        "upstream": [],
    }
    for standard, ch in _channels(inner.opt_obj("channelDs"), issues):
        with issues.item(f"downstream channel {ch.where('channelID')}"):
            result["downstream"].append(_downstream(ch, standard, issues))
    for standard, ch in _channels(inner.opt_obj("channelUs"), issues):
        with issues.item(f"upstream channel {ch.where('channelID')}"):
            result["upstream"].append(_upstream(ch, standard, issues))
    return result


# Copyright 2019-2026 Patrick Dreker <patrick@dreker.de>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
