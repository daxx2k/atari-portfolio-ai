#!/usr/bin/env python3
"""Prepare an isolated WebSockets 2.7.2 copy for the ESP32 speech build."""
import argparse
from pathlib import Path
import shutil

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="Installed WebSockets 2.7.2 directory")
parser.add_argument("destination", type=Path, help="New build-local library directory")
args = parser.parse_args()
if not any(line.strip() == "version=2.7.2" for line in
           (args.source / "library.properties").read_text().splitlines()):
    parser.error("expected WebSockets 2.7.2")
if args.destination.exists():
    parser.error("choose a new empty destination path; installed libraries are not modified")
original = (args.source / "src/WebSockets.cpp").read_text()
limit = "    if(header->payloadLen > WEBSOCKETS_MAX_DATA_SIZE) {"
allocation = "payload = (uint8_t *)malloc(header->payloadLen + 1);"
if original.count(limit) != 1 or original.count(allocation) != 1:
    parser.error("unexpected library source")
patched = original.replace(limit, "    if(header->payloadLen > 65536) {")
patched = patched.replace(
    allocation,
    "payload = (uint8_t *)(header->payloadLen > WEBSOCKETS_MAX_DATA_SIZE"
    " ? heap_caps_malloc(header->payloadLen + 1, MALLOC_CAP_SPIRAM | MALLOC_CAP_8BIT)"
    " : malloc(header->payloadLen + 1));",
)
shutil.copytree(args.source, args.destination)
(args.destination / "src/WebSockets.cpp").write_text(
    '#include "esp_heap_caps.h"\n' + patched, newline="\n"
)
