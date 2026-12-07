# [事件] Help Net Security 披露仿冒苹果页借 `Script Editor` 绕过 macOS 26.4 ClickFix 防护（2026-04）：清理磁盘诱饵与 AMOS 投递链

- **追踪批次**：`Hop-185B`
- **涉及地区**：全球（已升级至 macOS Tahoe 26.4+ 的桌面用户）
- **披露/更新时间**：2026-04-10
- **§0 准入自检**：符合 §0：完整还原攻击者为绕过苹果 macOS 26.4 新增的 Terminal 粘贴扫描警告，搭建仿冒苹果官方“释放 Mac 磁盘空间”网页，诱导点击“Execute”按钮借浏览器触发打开系统内置 `Script Editor` 并预填恶意脚本下载执行 AMOS 窃密木马的四阶段交互链。

## 1. 机制与诱骗面综述

2026 年 4 月 10 日，Help Net Security 报道 Jamf Threat Labs 发现的新型 macOS ClickFix 演化攻击。由于苹果在 macOS Tahoe 26.4 中专门上线了针对 Terminal 粘贴可疑命令的原生预警机制，攻击者迅速放弃传统的“复制命令粘贴进终端”套路，转而搭建高仿苹果官方风格的“如何释放 Mac 磁盘空间（reclaim disk space on your Mac）”排障网页：受害者点击页面上的“Execute”按钮后，浏览器弹出确认框请求打开 macOS 系统预装的 `Script Editor`（脚本编辑器），且打开时编辑框内已自动预填攻击者的 AppleScript/JXA 恶意代码；一旦用户按指引点击运行，脚本即悄无声息下载并执行 Atomic Stealer（AMOS）变种。

## 2. 端侧四阶段交互链

1. **入口诱骗（仿冒苹果官方“清理磁盘空间”指南页）**：攻击者借助搜索排障流量将 Mac 用户引流至高仿苹果官网视觉风格的“释放磁盘空间”帮助页面。
2. **绕过 macOS 26.4 终端粘贴警告（一键触发 `Script Editor`）**：页面不要求打开 Terminal 粘贴任何文本，而是提供醒目的“Execute”按钮，点击后触发浏览器协议弹窗询问“是否允许此网站打开脚本编辑器”。
3. **预填充恶意脚本诱导点击运行**：用户点击允许后，系统原生 `Script Editor` 自动弹出且代码窗口已预填好恶意脚本，诱使用户忽略潜在运行提示直接保存或点击运行。
4. **静默拉取并执行 AMOS 窃密木马**：脚本运行后立即在后台下载执行 Atomic Stealer（AMOS）变种，收割钥匙串、浏览器会话与加密钱包资产。

## 3. 核心要点提炼

- **精准反制苹果 macOS 26.4 Terminal 粘贴防护**：完全绕开 Terminal 进程与剪贴板粘贴环节，直接利用系统同样预装的 `Script Editor` 实现“零粘贴”社工执行。
- **“一键 Execute 预填脚本”比复制粘贴摩擦更低**：省去打开终端与 `Cmd+V` 步骤，进一步降低普通 Mac 用户的操作门槛与警觉性。
- **防线不能只盯 Terminal，必须同步覆盖系统原生脚本宿主**：`Script Editor`、Automator 与 Shortcuts 均已成为 ClickFix 绕过新目标。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：在企业非研发 Mac 上通过 MDM/应用控制策略直接禁用或限制 `com.apple.ScriptEditor2`（Script Editor）被浏览器外部协议唤起。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 监控浏览器派生或唤起 `Script Editor` 后紧随产生 `curl`/`zsh` 网络下载与 `/tmp` 落地执行行为，实时阻断载荷拉取。
- **page-tagger（端侧界面意图分类）**：在浏览器层精准识别仿冒苹果官方排障页中诱导点击按钮以 `applescript://` 打开“脚本编辑器”执行清理/修复代码的 ClickFix 变体。
- **3B Agent（端侧多模态语义研判）**：当网页按钮试图唤起本地 `Script Editor` 并预填包含远程 `curl`/`do shell script` 的混淆脚本时，在执行前即刻拦截并拆解骗局原理。

## 5. 一手验证来源

- [ClickFix campaign delivers Mac malware via fake Apple page - Help Net Security](https://www.helpnetsecurity.com/2026/04/10/clickfix-mac-malware-script-editor/)
