# Citation Formatter

问答引导式文献引用工具。输入 DOI 或标题，跟着提示一步步完成引用格式化。

零依赖，仅需 Python 3.10+。

## 安装

```bash
# 方式一：pip 安装（推荐，装好后任何目录下输入 citation 启动）
cd citation_formatter
pip install -e .

# 方式二：零安装，在项目根目录用 python -m 启动
cd E:\c\Qutip
python -m citation_formatter
```

## 快速体验

```
DOI 或标题 > 10.1021/acs.jpclett.2c03511
  查询中...
  [PPT] Sun Kewei, et al. The Journal of Physical Chemistry Letters 14.1 (2023): 221-229.

DOI 或标题 > Exciton Dynamics nanocavity monolayer
  搜索中...
  找到 3 条结果:
  [1] Sun, Shen, Gelin et al. (2023). Exciton Dynamics and Time-Resolved...
  [2] ...
  选择序号 (1-3)，或按 Enter 回到主页: 1
  [PPT] Sun Kewei, et al. The Journal of Physical Chemistry Letters 14.1 (2023): 221-229.
```

## 交互流程

1. 输入 **DOI**（以 `10.` 开头）或 **论文标题**
2. 输入标题时会展示搜索结果列表，选择序号确认
3. 选择 **引用场景**，Enter 使用当前默认
4. 展示格式化结果，可直接复制
5. Enter 继续下一条，`q` 退出

## 特殊命令

| 命令 | 作用 |
|------|------|
| `/场景` | 进入场景管理（增删改、切换默认场景） |
| `/帮助` | 查看帮助 |
| `/退出` | 退出程序 |

## 自定义场景

在主页输入 `/场景`，进入场景管理菜单：

```
============================================
  场景管理
============================================
  [PPT] ← 当前
    模板: {authors:1}, et al. {journal} ...
    作者格式: last_first_space
  ...
  [a] 添加场景
  [d] 删除场景
  [s] 设为当前场景
  [q] 返回主页

操作: a
```

选择 `a` 添加场景，按提示输入：

1. **场景名称** — 如 `公众号`、`推特`、`组会汇报`
2. **模板** — 使用下方字段自由组合
3. **作者格式** — 从 5 种中选一种

也可直接编辑 `~/.citation_formatter/scenarios.json`。

## 模板语法

| 字段 | 说明 | 修饰符 |
|------|------|--------|
| `{authors}` | 全部作者 | `:N` 仅显示前 N 人 |
| `{year}` | 出版年份 | — |
| `{title}` | 论文标题 | — |
| `{journal}` | 期刊全名 | — |
| `{volume}` | 卷号 | — |
| `{issue}` | 期号 | — |
| `{pages}` | 页码 | — |
| `{doi}` | DOI | — |

**模板示例：**

| 用途 | 模板 |
|------|------|
| PPT | `{authors:1}, et al. {journal} {volume}.{issue} ({year}): {pages}.` |
| 论文 | `{authors} ({year}). {title}. {journal}, {volume}({issue}), {pages}.` |
| 组会 | `{authors:2}, et al. {title} ({year}).` |
| 超简 | `{authors:1} ({year}).` |

## 作者姓名格式

| 格式 | 示例 |
|------|------|
| `last_first` | Sun, Kewei |
| `last_first_space` | Sun Kewei |
| `first_last` | Kewei Sun |
| `last_only` | Sun |
| `initials_last` | K. Sun |

## 内置场景

| 场景 | 模板 | 作者格式 |
|------|------|----------|
| PPT | `{authors:1}, et al. {journal} {volume}.{issue} ({year}): {pages}.` | last_first_space |
| 论文 | `{authors} ({year}). {title}. {journal}, {volume}({issue}), {pages}.` | last_first |
| 简洁 | `{authors:1} ({year}). {title}.` | last_only |
| 海报 | `{authors:3}, et al. {journal} ({year}).` | last_first_space |

## 数据来源

通过 [Crossref API](https://api.crossref.org) 查询文献元数据，免费，无需 API Key。
