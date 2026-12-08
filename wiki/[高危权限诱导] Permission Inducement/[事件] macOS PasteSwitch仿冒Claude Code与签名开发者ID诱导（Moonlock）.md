# [事件] macOS PasteSwitch仿冒Claude Code与签名开发者ID诱导（Moonlock）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M2/M3 PasteSwitch 仿冒 Claude Code/ChatGPT 站点与签名开发者 ID 诱导  
> **漏洞/事件标识**：`Moonlock — PasteSwitch Fake Claude Code & Signed Developer IDs` ｜ **公开日期**：2026-11-14 ｜ **采集批次**：`Hop 231B`（`v9.2.5`）

## 1. 核心机制与权限边界绕过分析
Moonlock 披露 **PasteSwitch** 团伙在 2026 年底通过投放 Google 搜索广告仿冒 Claude Code 与 ChatGPT 官方下载页，一方面沿用 ClickFix 诱导用户在 macOS 终端粘贴隐藏拉取载荷的命令绕过 Gatekeeper，另一方面滥用经苹果签名的开发者 ID 分发恶意 DMG 安装包，突破用户对签名软件的信任防线。

## 2. 界面诱骗与交互利用面（§0）
高仿热门 AI 开发工具官网安装页，提供“一键复制终端安装命令”或带合法苹果开发者签名的假 DMG 下载入口。

## 3. 端侧行为序列
1. 开发者搜索热门 AI 工具时误点仿冒广告页，进入高仿官方安装引导界面。
2. 页面诱导复制含隐藏载荷拉取逻辑的终端命令执行，或下载携带滥用苹果开发者签名的恶意 DMG。
3. 载荷绕过常规 Gatekeeper 拦截落地窃密器，窃取开发凭据、浏览器数据与加密资产。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 仿冒 AI 开发工具官网提示“复制以下官方一键安装脚本至 Terminal 运行，或下载 Apple 已签名安装包”。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 强化对剪贴板粘贴至终端执行的外链脚本告警，结合证书信誉与吊销列表拦截被滥用的苹果开发者签名包。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控终端执行含隐藏输出伪装的远程下载脚本及异常新签开发者证书 DMG 挂载行为。 |
| **page-tagger（界面识别）** | 识别搜索广告落地页中仿冒知名 AI/开发工具官网并提供一键复制终端命令的高危钓鱼页面。 |
| **3B Agent（端侧智能体）** | 当用户从非官方域名复制脚本粘贴至终端运行或挂载低信誉签名 DMG 时立即拦截并核验真实官网。 |

## 6. 一手来源与溯源证据
- [Moonlock (2026-11-14) — Downloading Claude Code? Watch Out for This Mac Malware Trap (PasteSwitch)](https://moonlock.com/claude-code-ads-spread-mac-malware)
