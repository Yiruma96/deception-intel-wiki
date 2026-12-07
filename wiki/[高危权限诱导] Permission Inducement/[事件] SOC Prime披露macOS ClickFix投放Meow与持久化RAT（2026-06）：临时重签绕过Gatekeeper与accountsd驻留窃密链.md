# [事件] SOC Prime 披露 macOS ClickFix 投放 Meow 与持久化 RAT（2026-06）：临时重签绕过 Gatekeeper 与 `accountsd` 驻留窃密链

- **追踪批次**：`Hop-171B`
- **涉及地区**：全球（俄语系威胁团伙，规避俄语区地理围栏，覆盖 25 个短命诱饵域名）
- **披露/更新时间**：2026-06-24
- **§0 准入自检**：满足 §0 准入要求：聚焦 SOC Prime 援引 Netskope Threat Labs 披露的 ClickFix 两阶段 macOS 攻击，覆盖终端无文件命令诱骗、临时重签绕过 Gatekeeper、`com.apple.accountsd` 持久化与桌面加密钱包代码注入链。

## 1. 机制与诱骗面综述

2026 年 6 月 24 日，SOC Prime 援引 Netskope Threat Labs（2026-05-31 追踪更新）披露了一起由俄语系团伙运营的 macOS ClickFix 社工活动，共关联 **25 个短命诱饵域名**。该活动已从单一信息窃密演进为“两阶段无文件感染链”：先借网页 ClickFix 诱骗受害者在终端执行命令拉起基于 AppleScript 的窃密木马 **Meow (DEBUG)**，再部署持久化远程访问木马（RAT），采用临时重签名（ad-hoc re-signing）绕过 Gatekeeper、在 `/tmp/shub_` 暂存数据、落地仿冒苹果系统服务的持久化 plist `com.apple.accountsd`，并对桌面端加密货币钱包应用实施侵入式代码注入。

## 2. 端侧四阶段交互链

1. 阶段 1（短命域名 ClickFix 终端诱骗）：攻击者批量注册 25 个同源短命诱饵域名，构造故障修复或人机校验弹窗，诱骗 macOS 用户复制终端命令粘贴运行，跳过浏览器下载拦截。
2. 阶段 2（无文件 AppleScript 与临时重签绕过）：终端通过 `curl` 与 `osascript` 启动 Meow (DEBUG) 窃密链，执行俄语地理围栏检查，并对释放载荷实施临时重签名以绕过 Gatekeeper 防护。
3. 阶段 3（全量窃密与桌面钱包代码注入）：集中收割浏览器凭据、即时通讯会话与加密钱包文件，同时直接篡改并注入本地桌面加密钱包应用包（App Bundle）以劫持后续交易。
4. 阶段 4（仿冒系统服务持久化驻留）：在 `/tmp/shub_` 暂存外传数据的同时，写入伪装为 `com.apple.accountsd` 的持久化 plist，确保持久化 RAT 随系统长期存活。

## 3. 核心要点提炼

- 窃密木马向持久化 RAT 演进：不再“一锤子买卖”式窃取即走，而是叠加持久化远控与桌面钱包包体代码注入，危害周期大幅拉长。
- 临时重签 + 仿冒系统命名：`ad-hoc re-signing` 与 `com.apple.accountsd` 精准针对 Gatekeeper 校验与人工排查盲区。
- 应急处置须重装桌面钱包：因攻击者直接向本地钱包应用包注入恶意代码，单纯删掉 plist 仍留后患，必须彻底重装全部桌面钱包应用。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：重点监控交互式终端派生的 `curl` + `osascript` 链、`/tmp/shub_` 暂存写入、加密钱包 App Bundle 代码签名篡改及仿冒 `com.apple.accountsd` 的持久化 plist。
- **HSDR（高敏权限动态收敛）**：对企业终端收紧终端执行权限，定期审计 `LaunchAgents`/`LaunchDaemons` 中伪装 `com.apple.*` 命名但非 Apple 官方签名的条目。
- **page-tagger**：在浏览器前置层拦截 25+ 短命诱饵域名上的 ClickFix“复制修复命令到终端执行”欺骗卡片。
- **3B Agent**：串联网页复制事件、终端无文件拉取、临时重签动作与桌面钱包包体修改，实现跨阶段高危阻断。

## 5. 一手验证来源

- [macOS ClickFix Lures Deploy an AppleScript Stealer and Persistent RAT - SOC Prime](https://socprime.com/active-threats/macos-clickfix-lures-deploy-an-applescript-stealer-and-persistent-rat/)
