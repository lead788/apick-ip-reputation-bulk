#!/usr/bin/env python3
"""IP 평판·위치 일괄 조회 — 접속 로그의 IP 목록을 국가·통신사·VPN·중계접속·호스팅 여부로 분류해 이상 접속을 가려냅니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
