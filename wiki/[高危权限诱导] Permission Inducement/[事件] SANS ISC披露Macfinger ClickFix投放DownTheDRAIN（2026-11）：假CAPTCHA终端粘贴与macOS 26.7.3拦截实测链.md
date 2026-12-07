# [事件] SANS ISC 披露 Macfinger ClickFix 投放 `DownTheDRAIN`（2026-11）：假 CAPTCHA 终端粘贴与 macOS 26.7.3 拦截实测链

- **追踪批次**：`Hop-177B`
- **涉及地区**：全球（macOS Apple Silicon 终端，SANS ISC Brad Duncan 实机追踪）
- **披露/更新时间**：2026-11-13
- **§0 准入自检**：满足 §0 准入要求：基于 SANS ISC 研究员 Brad Duncan 2026-11-13 实机分析，完整还原 Macfinger 假 CAPTCHA ClickFix 诱导终端粘贴拉取 5 KB Bash 脚本及 35 MB arm64 `DownTheDRAIN` 载荷落盘 `$HOME/Library/Caches/com.apple.update` 及 macOS 26.7.3 原生拦截移入废纸篓实测链。

## 1. 机制与诱骗面综述

2026 年 11 月 13 日，SANS Internet Storm Center（ISC）研究员 Brad Duncan 发布实机跟踪日记，将持续活跃的 **Macfinger ClickFix** 活动所投递的 macOS 窃密木马正式命名为 **`DownTheDRAIN`**。该活动通过假 CAPTCHA 验证页诱导受害者将恶意指令粘贴至 macOS Terminal，拉取 5 KB Bash 安装脚本，随后下载约 35 MB 的 arm64 Mach-O 二进制并伪装系统更新落盘至 `$HOME/Library/Caches/com.apple.update`，向远端 `/api/t` 发起 HTTP POST 通信；实测同时显示，运行 **macOS 26.7.3** 的 Mac mini 成功在敏感数据外传前将该载荷拦截并自动移入废纸篓（Move to Trash），印证了及时更新系统内置防护（XProtect）的实战价值。

## 2. 端侧四阶段交互链

1. 阶段 1（假 CAPTCHA 页面 ClickFix 诱骗）：受害者在被注入恶意脚本的网页遭遇 Macfinger 假 CAPTCHA 验证框，页面给出分步指令引导复制命令并粘贴至 Terminal。
2. 阶段 2（Bash 脚本拉取 35 MB 原生载荷）：终端执行后经 `?force=1` 路径下载 5 KB Bash 脚本，进而拉取约 35 MB 的 arm64 Mach-O `DownTheDRAIN` 窃密载荷。
3. 阶段 3（伪装 `com.apple.update` 落盘用户缓存）：载荷伪装成苹果官方更新组件保存至 `$HOME/Library/Caches/com.apple.update` 并向 C2 端口 `8133` 的 `/api/t` 发起回连。
4. 阶段 4（系统 XProtect 实时拦截 vs 旧版失陷）：在已更新至 macOS 26.7.3 的主机上被系统拦截并移入废纸篓；而在未及时更新的旧版终端上则继续展开钥匙串与加密钱包抽干。

## 3. 核心要点提炼

- 仿冒苹果命名落盘用户缓存：`$HOME/Library/Caches/com.apple.update` 无需管理员权限即可写入，且命名极具迷惑性。
- macOS 26.7.3 原生拦截实证：系统在载荷发起 4 次回连尝试后即阻断并移入废纸篓，说明及时保持 macOS 与 XProtect 更新可有效兜底。
- 明确的网络与文件指标：`?force=1` 下载模式、8133 端口 `/api/t` POST 通信与 35 MB 级 Go/Mach-O 体积构成清晰特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：重点监控交互式 Terminal 派生脚本向 `$HOME/Library/Caches/com.apple.*` 写入未公证大体积 Mach-O 并向非常规端口（如 8133）发起 `/api/t` POST 的行为链。
- **HSDR（高敏权限动态收敛）**：强制保持 macOS 升级至 26.7.3+ 及 XProtect 规则自动更新，同时启用 26.4+ 终端粘贴命令预扫描。
- **page-tagger**：在浏览器前置层拦截假 CAPTCHA 人机校验叠加“打开 Terminal 粘贴运行”的 ClickFix 弹窗。
- **3B Agent**：串联网页剪贴板注入、终端下载脚本与仿冒 `com.apple.*` 缓存二进制执行，实现端侧秒级拦截。

## 5. 一手验证来源

- [Macfinger ClickFix campaign sends DownTheDRAIN infostealer for macOS - SANS ISC](https://isc.sans.edu/diary/Macfinger+ClickFix+campaign+sends+DownTheDRAIN+infostealer+for+macOS/33518/)
