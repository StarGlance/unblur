#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unblur 停点闸门（代码级拦截）

保证两次停点是真实的：
  stop1 = 复述确认（第 1 轮后）
  stop2 = 术语认领（第 2 轮后）

用法：
  python script/stop_gate.py init                      # 会话开始，重置状态并生成本轮确认码
  python script/stop_gate.py confirm stop1 --code K3F9Q2 --note "用户确认原话片段"
  python script/stop_gate.py confirm stop2 --code K3F9Q2 --note "用户认领原话片段"
  python script/stop_gate.py require stop1             # 进入第 2 轮前必须通过
  python script/stop_gate.py require stop2             # 进入第 3 轮前必须通过（隐含 stop1）
  python script/stop_gate.py status                    # 查看当前状态

退出码：0 = 放行；2 = 拦截（必须停下询问用户）。
confirm 只能按 stop1 → stop2 顺序记录，且各自只能确认一次；
--code 必须与 init 生成的本轮确认码一致（确认码展示给用户，
用户回复中应包含该码），防止 AI 代替用户伪造确认；
状态文件留下完整时间戳留痕。
"""
import argparse
import json
import os
import secrets
import sys
from datetime import datetime, timezone

STATE_DIR = os.environ.get(
    "UNBLUR_STATE_DIR", os.path.join(os.getcwd(), ".unblur")
)
STATE_FILE = os.path.join(STATE_DIR, "gate.json")
STOPS = ("stop1", "stop2")
LABEL = {
    "stop1": "复述确认（第 1 轮：需求复述 ≤300 字，等用户确认）",
    "stop2": "术语认领（第 2 轮：专业术语复述 ≤500 字，等用户认领）",
}


def fail(msg, code=2):
    print(f"[拦截] {msg}")
    print("[拦截] 退出码 2 —— 禁止继续执行流程，先停下询问用户。")
    sys.exit(code)


def load_state():
    if not os.path.exists(STATE_FILE):
        fail("找不到状态文件，先执行：python script/stop_gate.py init")
    with open(STATE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_state(state):
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def now():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def cmd_init(_args):
    state = {
        "session_started_at": now(),
        "code": secrets.token_hex(3).upper(),
        "stop1": None,
        "stop2": None,
        "log": [],
    }
    save_state(state)
    print(f"[闸门] 会话已初始化（{STATE_FILE}）。两个停点均未确认。")
    print(f"[闸门] 本轮确认码：{state['code']}（请展示给用户，其确认与认领的回复中需包含此码）")


def cmd_confirm(args):
    if args.stop not in STOPS:
        fail(f"未知停点 {args.stop!r}，可选值：{'、'.join(STOPS)}")
    state = load_state()
    expected = state.get("code")
    if not expected:
        fail("状态文件里没有本轮确认码，请重新执行 init 后再确认。")
    if (args.code or "").strip().upper() != expected:
        fail(f"确认码不符（收到的不是本轮 {expected}）——该确认不是用户亲口做出的，禁止记录。")
    if state.get(args.stop):
        fail(f"{args.stop} 已于 {state[args.stop]['at']} 确认过，不得重复确认。")
    if args.stop == "stop2" and not state.get("stop1"):
        fail("stop2 必须在 stop1 确认之后才能记录，禁止跳过复述确认。")
    if not (args.note or "").strip():
        fail('confirm 必须附 --note "用户回复的原话片段"，空确认视为未确认。')
    record = {"at": now(), "note": args.note.strip()}
    state[args.stop] = record
    state["log"].append({"event": f"confirm {args.stop}", **record})
    save_state(state)
    print(f"[闸门] {args.stop} 已记录：{LABEL[args.stop]}")
    print(f"[闸门] 用户原话片段：{record['note']}")
    if args.stop == "stop1":
        print("[闸门] 下一步：进入第 2 轮（专业术语复述），结束后仍须停下等认领。")
    else:
        print("[闸门] 两个停点均已确认，可连续执行第 3–5 步。")


def cmd_require(args):
    if args.stop not in STOPS:
        fail(f"未知停点 {args.stop!r}，可选值：{'、'.join(STOPS)}")
    state = load_state()
    if not state.get("stop1"):
        fail("stop1（复述确认）未确认 —— 必须先给出 ≤300 字复述与假设，停下等用户确认。")
    if args.stop == "stop2" and not state.get("stop2"):
        fail("stop2（术语认领）未确认 —— 必须先展示专业术语并复述 ≤500 字，停下等用户认领。")
    print(f"[放行] {args.stop} 已确认，可继续。")


def cmd_status(_args):
    if not os.path.exists(STATE_FILE):
        fail("尚未初始化（无状态文件）。")
    state = load_state()
    for stop in STOPS:
        rec = state.get(stop)
        if rec:
            print(f"[状态] {stop} = 已确认 @ {rec['at']}（用户：{rec['note']}）")
        else:
            print(f"[状态] {stop} = 未确认 —— {LABEL[stop]}")
    print(f"[状态] 留痕 {len(state.get('log', []))} 条，文件：{STATE_FILE}")


def main():
    parser = argparse.ArgumentParser(description="Unblur 停点闸门")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="会话开始，重置两个停点").set_defaults(func=cmd_init)

    p_confirm = sub.add_parser("confirm", help="记录一次真实的用户确认")
    p_confirm.add_argument("stop", choices=STOPS)
    p_confirm.add_argument("--code", default="", help="本轮确认码（必须与 init 生成的一致）")
    p_confirm.add_argument("--note", default="", help="用户回复的原话片段（必填）")
    p_confirm.set_defaults(func=cmd_confirm)

    p_require = sub.add_parser("require", help="闸门检查：未确认则拦截（退出码 2）")
    p_require.add_argument("stop", choices=STOPS)
    p_require.set_defaults(func=cmd_require)

    sub.add_parser("status", help="查看停点状态").set_defaults(func=cmd_status)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
