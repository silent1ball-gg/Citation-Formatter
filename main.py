import sys

from .fetcher import fetch_by_doi, search_by_title
from .formatter import format_citation
from .scenarios import FORMAT_LABELS, FORMAT_OPTIONS, add, delete, get, load


def _is_doi(s: str) -> bool:
    return s.startswith("10.") and "/" in s


def _pick(items: list) -> int | None:
    for i, p in enumerate(items):
        authors = ", ".join(a.family for a in p.authors[:3])
        if len(p.authors) > 3:
            authors += " et al."
        print(f"  [{i + 1}] {authors} ({p.year}). {p.title[:70]}")
        if p.journal:
            extra = p.journal
            if p.volume:
                extra += f" {p.volume}"
                if p.issue:
                    extra += f".{p.issue}"
            if p.pages:
                extra += f": {p.pages}"
            print(f"      {extra}")
        print()

    while True:
        try:
            raw = input(f"选择序号 (1-{len(items)})，或按 Enter 回到主页: ").strip()
            if not raw:
                return None
            i = int(raw) - 1
            if 0 <= i < len(items):
                return i
        except (ValueError, EOFError):
            pass
        print(f"请输入 1-{len(items)}。")


def _pick_scene(scenarios: dict, current: str) -> str:
    names = list(scenarios.keys())
    print(f"\n可用场景: {', '.join(names)}")
    print(f"当前默认场景: {current}")
    choice = input(f"选择场景 [{current}]: ").strip()
    return choice if choice in scenarios else current


def _scene_menu(scenarios: dict, current: str) -> str:
    while True:
        print()
        print("=" * 44)
        print("  场景管理")
        print("=" * 44)
        for name, cfg in scenarios.items():
            marker = " ← 当前" if name == current else ""
            print(f"  [{name}]{marker}")
            print(f"    模板: {cfg['template']}")
            print(f"    作者格式: {cfg['author_format']}")
            print()
        print("  [a] 添加场景")
        print("  [d] 删除场景")
        print("  [s] 设为当前场景")
        print("  [q] 返回主页")
        print()

        cmd = input("操作: ").strip().lower()

        if cmd == "q":
            return current
        elif cmd == "a":
            _scene_add(scenarios)
        elif cmd == "d":
            name = input("删除场景名: ").strip()
            if name in ("PPT", "论文", "简洁", "海报"):
                print("内置场景不可删除。")
            elif delete(name):
                scenarios = load()
                if current == name:
                    current = "PPT"
                print(f"'{name}' 已删除。")
            else:
                print(f"场景 '{name}' 不存在。")
        elif cmd == "s":
            name = input("设为当前场景名: ").strip()
            if name in scenarios:
                current = name
                print(f"当前场景已切换为: {current}")
            else:
                print(f"场景 '{name}' 不存在。")


def _scene_add(scenarios: dict) -> None:
    name = input("场景名称: ").strip()
    if not name:
        return
    if name in scenarios:
        print(f"场景 '{name}' 已存在。")
        return

    print()
    print("可用字段: {authors}, {authors:N}, {year}, {title}, {journal}, {volume}, {issue}, {pages}, {doi}")
    print("示例: {authors:1}, et al. {journal} {volume}.{issue} ({year}): {pages}.")
    template = input("模板: ").strip()
    if not template:
        return

    print()
    print("作者格式:")
    for i, (k, v) in enumerate(FORMAT_LABELS.items()):
        print(f"  [{i + 1}] {k} → {v}")
    try:
        idx = int(input(f"选择格式 (1-{len(FORMAT_OPTIONS)}) [1]: ").strip() or "1") - 1
        fmt = FORMAT_OPTIONS[idx]
    except (ValueError, IndexError):
        fmt = "last_first"

    add(name, template, fmt)
    print(f"场景 '{name}' 已保存。")


def _print_result(paper, scenarios: dict, current_scene: str) -> None:
    print()
    print("=" * 50)
    print(f"  {paper.title}")
    authors = ", ".join(a.family for a in paper.authors)
    print(f"  {authors} | {paper.journal} | {paper.year}")
    print("=" * 50)

    scene_name = _pick_scene(scenarios, current_scene)
    scenario = scenarios[scene_name]
    result = format_citation(paper, scenario["template"], scenario["author_format"])
    print()
    print(f"  [{scene_name}] {result}")
    print()


def main():
    scenarios = load()
    current = "PPT"

    print()
    print("  \033[1m文献引用格式化工具\033[0m")
    print("  输入 DOI 或标题，自动生成引用")
    print("  输入 /场景 管理场景，/帮助 查看帮助，/退出 退出")
    print()

    while True:
        try:
            raw = input("DOI 或标题 > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not raw:
            continue

        # Commands
        if raw.startswith("/"):
            cmd = raw[1:].lower()
            if cmd in ("退出", "quit", "q"):
                break
            elif cmd in ("帮助", "help", "h"):
                print()
                print("  直接输入 DOI (以 10. 开头) 或论文标题即可。")
                print("  输入 /场景 管理引用场景。")
                print("  输入 /退出 退出程序。")
                print()
            elif cmd in ("场景", "scene", "s"):
                current = _scene_menu(scenarios, current)
            else:
                print(f"未知命令: /{cmd}")
            continue

        # DOI path
        if _is_doi(raw):
            print(f"  查询中...")
            paper = fetch_by_doi(raw)
            if not paper:
                print(f"  未找到该 DOI 对应的文献，请检查。")
                continue
            _print_result(paper, scenarios, current)
            current = input("继续? Enter 继续 / q 退出: ").strip().lower()
            if current == "q":
                break
            continue

        # Title search path
        print(f"  搜索中...")
        papers = search_by_title(raw, rows=5)
        if not papers:
            print("  未找到匹配的文献，请尝试更精确的关键词。")
            continue

        print(f"\n  找到 {len(papers)} 条结果:\n")
        idx = _pick(papers)
        if idx is None:
            continue

        paper = papers[idx]
        _print_result(paper, scenarios, current)
        current = input("继续? Enter 继续 / q 退出: ").strip().lower()
        if current == "q":
            break

    print("  再见。")


if __name__ == "__main__":
    main()
