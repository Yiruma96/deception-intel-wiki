# SecurityWeek ClickLock Stealer 进程查杀与模块化钥匙串脚本 ClickFix 窃密链

- **追踪批次**：`Hop 217B`（v8.5.5）
- **涉及地区**：欧洲（占比超 50%）及全球 33 个国家（macOS 用户）
- **披露/更新时间**：2026-07-16
- **所属子类**：`M3/M4（仿冒 Cloudflare 验证 ClickFix 终端粘贴 + 进程查杀解锁数据库 + 四模块脚本窃取钥匙串）`（macOS）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

SecurityWeek 于 2026 年 7 月 16 日披露了 Group-IB 追踪的 macOS 窃密活动 ClickLock Stealer（覆盖 33 国逾百名受害者，其中欧洲占比超 50%）。攻击者利用 SEO 投毒与被入侵站点将 macOS 用户引导至高仿 Cloudflare 人机验证的 ClickFix 页面，诱骗复制 Bash 命令粘贴至 Terminal 运行；首阶段编排脚本无需任何系统漏洞或提权，直接拉取四大独立模块脚本（凭据窃取、加密货币窃取、钥匙串窃取、后门植入），并**主动查杀正在占用凭据数据库的浏览器/钱包进程**以解除文件锁，打包钥匙串、6 条区块链地址、FTP 凭据与 Shell 历史经 Telegram Bot 外传后自毁窃密脚本、仅留后门驻留。

## 2. 端侧四阶段交互链

1. 【阶段1·SEO 投毒与仿冒 Cloudflare ClickFix 页面】受害者经搜索结果或社交链接落入仿冒 Cloudflare 验证页，页面提示复制一段 Bash 命令粘贴至 macOS Terminal 完成验证。
2. 【阶段2·用户自执行编排脚本绕过 Gatekeeper】由于命令由用户在自身终端上下文中直接执行，无需漏洞利用即绕过 Gatekeeper，并立即拉取四个模块化子脚本。
3. 【阶段3·主动查杀占用进程解锁凭据库与钥匙串收割】脚本强制结束正在运行的浏览器或钱包进程以释放数据库锁，全面采集浏览器凭据、密码管理器扩展、6 条区块链钱包地址、macOS 钥匙串、FTP 凭据与 Shell 历史。
4. 【阶段4·Telegram Bot 外传并自毁窃密模块仅留后门】将窃取资产打包上传至攻击者 Telegram Bot，随即删除 3 个窃密脚本清理取证痕迹，仅保留持久化后门长期潜伏。

## 3. 核心要点提炼

- 点明了 macOS ClickFix 窃密木马的新型工程手法——**主动进程查杀（Process Killing）解除浏览器/钱包 SQLite 锁** + **模块化四脚本拆解并在外传后阅后即焚**。
- 全程零漏洞、零提权，仅凭受害者一次复制粘贴即可完成横跨 33 国的规模化钥匙串与加密资产收割。
- 端侧行为检测应高度警惕“Terminal 粘贴执行远程脚本 → 突然 `killall`/`pkill` 浏览器进程 → 读取钥匙串/浏览器配置 → 外联 `api.telegram.org`”的四段式特征链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：在浏览器层拦截仿冒 Cloudflare 人机验证页向剪贴板写入含 `curl`/`bash` 的一键复制脚本；在企业网关对非业务终端外联 `api.telegram.org` 实施审计阻断。
- **HSDR（端侧运行时行为审计）**：基于 ESF 关联告警 `Terminal`/`zsh` 启动远程 Bash 脚本后短时间内强制 `pkill`/`killall` 浏览器进程、枚举钥匙串与浏览器配置目录并上传至 Telegram Bot 的完整杀伤链。
- **page-tagger（界面与话术语义识别）**：对“Cloudflare 验证：请按 Command+Space 打开终端粘贴并回车”的典型 macOS ClickFix 钓鱼弹窗进行高危视觉与语义拦截。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到终端脚本试图强制关闭正在使用的浏览器并读取钥匙串时，立即终止脚本进程树并弹出高危窃密告警。

## 5. 一手验证来源

- [SecurityWeek — ClickLock Stealer Bypasses macOS Security With Social Engineering, Process Killing](https://www.securityweek.com/clicklock-stealer-bypasses-macos-security-with-social-engineering-process-killing/)（收录日期：2026-12-08）
