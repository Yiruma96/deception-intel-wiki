# [事件] HPE Threat Labs 深度解密 AMOS 窃密木马（2026-08）：ChatGPT 与 Grok 共享链接 ClickFix 及加密 AppleScript 逆向链

- **追踪批次**：`Hop-182B`
- **涉及地区**：全球（macOS 桌面终端与企业边界）
- **披露/更新时间**：2026-08-23
- **§0 准入自检**：符合 §0：完整追踪 Atomic macOS Stealer（AMOS）从 Google 搜索广告滥用 ChatGPT/Grok 共享对话链接实施 ClickFix 诱骗，到 2026 年初转向传统工具类诱饵的投递演进，并深入拆解其内嵌加密 AppleScript 载荷与 Keychain/浏览器窃密检测手册。

## 1. 机制与诱骗面综述

2026 年 8 月 23 日，HPE Threat Labs 发布 Atomic macOS Stealer（AMOS）深度逆向与威胁狩猎指南。报告系统梳理了 AMOS 在 2025 年底至 2026 年的投递手法切换：2025 年 12 月，攻击者大规模购买 Google 搜索广告，将用户引流至托管在合法 ChatGPT 与 Grok 共享对话链接中的 ClickFix 假教程，诱导在 macOS Terminal 粘贴单行恶意命令；2026 年 1 月起，投递渠道仍维持赞助搜索广告，但诱饵重新回流至更隐蔽的常规 macOS 效率工具伪装方案。技术层面，HPE 完整揭开了 AMOS 核心加密 AppleScript 载荷的解密管线，指出解密后即可精确还原其假弹窗套密、浏览器数据、Keychain 条目与主机信息外传基础设施。

## 2. 端侧四阶段交互链

1. **入口引流（赞助搜索广告 → AI 共享对话 / 工具伪装页）**：受害者搜索常见 macOS 排障或实用工具时点击 Google 置顶广告，跳转至合法 ChatGPT/Grok 共享链接或仿冒工具下载页。
2. **ClickFix 终端单行指令诱骗**：页面展示分步指引诱导用户复制单行 Shell 命令并粘贴至 macOS Terminal 执行，绕过浏览器下载隔离与常规 Gatekeeper 弹窗。
3. **加密 AppleScript 核心载荷解密展开**：初始脚本拉取并解密内嵌加密的 AppleScript 窃密核心，借此躲避静态字符串扫描与传统杀软规则。
4. **全量凭据收割与企业横向跳板**：核心载荷在端侧诱导获取口令并收割浏览器凭据、macOS Keychain 条目与系统画像数据打包外传，为攻击者进一步渗透企业内网提供初始入口。

## 3. 核心要点提炼

- **清晰勾勒 2025–2026 年 AMOS 诱饵轮动轨迹**：从轰动一时的 ChatGPT/Grok 共享链接 ClickFix 迅速切换回传统工具类赞助广告，规避防御方针对 AI 域名的单一规则。
- **内嵌加密 AppleScript 成为主流抗分析标配**：响应团队必须具备动态/自动化解密管线方能提取真实 C2 与窃密范围。
- **AMOS 已演变为企业网络入侵的常见初始入口**：单台员工 Mac 失守的 Keychain 与浏览器会话直接威胁下游企业云与内网资产。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立针对 `osascript` 执行高频混淆/加密载荷的静态与命令行熵值规则，并持续监控伪装热门 Mac 工具的赞助广告落地域名。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 捕获 Terminal 管道执行远程脚本后派生 `osascript` 解密运行、弹窗套密及集中读取浏览器数据库与 Keychain 的完整进程链。
- **page-tagger（端侧界面意图分类）**：同步覆盖 AI 共享对话页与传统 Mac 工具排障博客中的 ClickFix 终端粘贴指令块，阻断首步复制执行。
- **3B Agent（端侧多模态语义研判）**：结合赞助广告来源上下文、剪贴板单行管道命令与后续加密 `osascript` 行为，即时判定为 AMOS 窃密链并阻断外联。

## 5. 一手验证来源

- [Decrypting AMOS (Atomic macOS Stealer) - HPE Threat Labs](https://community.hpe.com/t5/hpe-threat-labs/decrypting-amos-atomic-macos-stealer/ba-p/7271795)
