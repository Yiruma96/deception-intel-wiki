# [事件] macOS欺骗性DMG背景图诱导拖入终端绕过Gatekeeper与OCR检测（Huntress）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3 欺骗性 DMG 背景图诱导拖入终端绕过 Gatekeeper 与 Vision OCR 检测  
> **漏洞/事件标识**：`Huntress — Deceptive Installers Targeting macOS` ｜ **公开日期**：2026-06-10 ｜ **采集批次**：`Hop 234B`（`v9.4.0`）

## 1. 核心机制与权限边界绕过分析
Huntress 深入剖析 2026 年针对 macOS 的欺骗性 DMG 安装器工业化诱骗手法：攻击者在磁盘镜像隐藏 `.background` 目录嵌入精致品牌背景图，手把手引导用户打开终端并将恶意文件拖入终端按回车运行（或以“破解软件无法公证”为借口配合 `Open Gatekeeper friendly` 等文件名编码指令），以此规避 Gatekeeper 拦截；Huntress 同时提出基于 Endpoint Security `VIRTUAL` 挂载事件与 Apple Vision OCR 提取背景图诱导文本的前置检测方案。

## 2. 界面诱骗与交互利用面（§0）
高仿 Arc 浏览器、Chrome Setup 等官方安装窗口，在 DMG 文件夹背景中直接绘制分步绕过 Gatekeeper 的视觉操作指引。

## 3. 端侧行为序列
1. 用户从钓鱼站或破解软件站下载假冒 Arc/Chrome 等品牌的 `.dmg` 磁盘镜像并双击挂载。
2. 挂载窗口渲染 `.background` 隐藏诱导图，指导用户打开 Terminal 并把恶意图标拖入终端回车执行。
3. 载荷绕过常规双击 Gatekeeper 警告直接运行，迅速收割钥匙串、浏览器 Cookie 与加密钱包。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 背景图逐字引导“打开终端并将安装图标拖入窗口后按 Enter 执行”或标注 `Open Gatekeeper friendly` 弱化警觉。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 拦截从 `/Volumes` 虚拟挂载点拖入终端执行未公证二进制或 `.scpt` 脚本的高危交互链。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 监听 `VIRTUAL` 类型挂载事件，自动扫描 `.background` 隐藏背景图并结合 OCR 识别绕过 Gatekeeper 诱导话术。 |
| **page-tagger（界面识别）** | 对 DMG 挂载窗口背景图及镜像内可疑拼写变异文件名（如 `Terminl`、`.scpt`）执行视觉与文本双模拦截。 |
| **3B Agent（端侧智能体）** | 发现新挂载虚拟镜像包含绕过 Gatekeeper 诱导指引或试图引导拖入终端执行时立即弹窗阻断并卸载镜像。 |

## 6. 一手来源与溯源证据
- [Huntress (2026-06-10) — Deceptive Installers: How Fake Apps Target macOS](https://www.huntress.com/blog/deceptive-installers-macos-infostealers)
