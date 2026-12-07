# [事件] North Pole Security 解析 MacSync 隐藏点文件与假 Claude 广告链（2026-12）：被盗广告账号、`/tmp` 隐藏载荷与 Santa 规则

- **追踪批次**：`Hop-187B`
- **涉及地区**：全球（搜索 Claude Code / Codex / Homebrew 的 macOS 开发者）
- **披露/更新时间**：2026-12-04
- **§0 准入自检**：符合 §0：披露攻击者滥用被盗 Google 广告账号定向狙击搜索“claude code mac download”、Codex 与 Homebrew 的 macOS 开发者，借假安装页面诱导在 `zsh` 或 JXA 中执行脚本下载 `/tmp/helper` 与 `/tmp` 隐藏点文件（dotfiles）载荷投递 MacSync，并给出 Santa Package/DNS/CEL 阻断规则。

## 1. 机制与诱骗面综述

2026 年 12 月 4 日，North Pole Security 在 Santa Advent 2026 Day 4 专栏中剖析结合 Cato Networks 情报发现的“假 Claude Code / Codex / Homebrew 恶意广告与 `/tmp` 隐藏点文件”攻击链。攻击者利用被盗广告主账号在 Google 搜索投放针对“claude code mac download”等高频开发者关键词的恶意广告，将受害者导向仿冒安装页：页面提供的“一键安装命令”诱导用户在 `zsh` 终端运行脚本下载并启动 `/tmp/helper` 或隐藏为 `/tmp/.*` 点文件的 MacSync 窃密载荷，部分变种更改用 JXA（JavaScript for Automation）隐蔽释放载荷，且同步向 LaunchAgents 写入仿冒 `com.apple.` 的持久化 plist。

## 2. 端侧四阶段交互链

1. **入口劫持（被盗 Google 广告账号精准狙击 AI 开发工具）**：开发者搜索“claude code mac download”、Codex 或 Homebrew 时点击置顶恶意广告，跳转至高度仿真的假官方安装指南页。
2. **命令行与 JXA 诱骗执行**：假安装页提供看似标准的单行安装命令，诱导开发者在 `zsh` 中执行或触发 JXA 脚本，彻底绕过浏览器下载与 Gatekeeper 常规拦截。
3. **`/tmp` 隐藏点文件落地与伪装持久化**：脚本将 MacSync 二进制载荷以 `/tmp/helper` 或隐藏点文件（dotfiles）形式写入临时目录静默运行，同时向用户级 LaunchAgents 写入伪装 `com.apple.` 命名的 plist 维持驻留。
4. **Santa 规则多层收敛**：通过 Santa 2026.9+ Package 规则、DNS 拦截与禁止向 `LaunchAgents`/`LaunchDaemons` 写入非官方 `com.apple.` plist 规则切断落地与持久化。

## 3. 核心要点提炼

- **AI 编程工具（Claude Code / Codex）成为 2026 年底开发者 Mac 钓鱼头号诱饵**：直接切中研发人员习惯复制单行终端命令安装 CLI 工具的日常肌肉记忆。
- **`/tmp` 隐藏点文件（dotfiles）+ JXA 双重隐身**：躲避普通目录检查与纯 Bash 命令监控。
- **前置阻断 `/tmp` 可执行点文件与伪造 `com.apple.` plist 写入**：可在窃密载荷收割 SSH/云密钥前直接斩断执行链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：部署 Santa 2026.9+ 规则禁止执行 `/tmp/` 下的未签名点文件与临时 helper 二进制，并拦截用户级 `LaunchAgents` 中异常写入 `com.apple.*` 命名 plist。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控 `zsh` 或 `osascript -l JavaScript`（JXA）下载二进制至 `/tmp` 并立刻赋予执行权限启动的异常开发者终端链。
- **page-tagger（端侧界面意图分类）**：在浏览器端识别搜索广告落地页中非官方域名（非 `anthropic.com`/`brew.sh`/`openai.com`）却展示“复制命令安装 Claude Code/Homebrew”的高仿钓鱼页。
- **3B Agent（端侧多模态语义研判）**：核验当前下载页域名与目标工具官方域名的归属一致性，发现非官方域名诱导执行 `/tmp` 下载命令时即刻阻断粘贴并提示风险。

## 5. 一手验证来源

- [MacSync payloads hidden as dotfiles in /tmp | Santa Advent 2026 Day 4 - North Pole Security](https://northpole.security/advent/2026/4)
