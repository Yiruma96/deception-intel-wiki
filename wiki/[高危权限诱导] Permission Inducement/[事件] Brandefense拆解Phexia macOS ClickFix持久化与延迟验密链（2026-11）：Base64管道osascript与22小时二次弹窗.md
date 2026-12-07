# [事件] Brandefense 拆解 Phexia macOS ClickFix 持久化与延迟验密链（2026-11）：Base64 管道 `osascript` 与 22 小时二次弹窗

- **追踪批次**：`Hop-179B`
- **涉及地区**：全球（macOS 企业与个人终端）
- **披露/更新时间**：2026-11-05
- **§0 准入自检**：符合 §0：聚焦 Phexia 通过 ClickFix 落地无明文脚本磁盘痕迹的 Base64 管道 `osascript` 持久化、假系统偏好弹窗计时规律（1–8 分钟初验 + 22 小时延迟二次弹窗）与 LastPass/NordPass 凭据掠夺。

## 1. 机制与诱骗面综述

2026 年 11 月 5 日，Brandefense 研究团队发布 Phexia macOS ClickFix 窃密链深度拆解。文章重点揭示了该威胁在端侧规避传统磁盘扫描与拉长社工周期的两大隐蔽手法：其一，持久化 LaunchAgent 仅在磁盘留下 `.plist` 文件，运行时动态解码内嵌 Base64 加载器并直接通过管道送入 `osascript` 执行，磁盘上不落任何可读恶意脚本；其二，时序遥测显示假“System Preferences”密码弹窗除在执行后 1 至 8 分钟内首次诱骗外，还会在感染约 22 小时后乃至后续数日发起延迟二次验密，配合 4 个顺次轮询的 Polygon RPC 节点（每节点 15 秒超时）持续收割登录钥匙串、浏览器会话及 LastPass/NordPass 扩展数据。

## 2. 端侧四阶段交互链

1. **入口诱骗（`T1204.004` 恶意复制粘贴）**：受害者在 ClickFix 诱导页复制伪造修复命令并在 Terminal 执行，触发无落地脚本的初始载荷拉取。
2. **无文件化持久化（Base64 管道直通 `osascript`）**：恶意程序写入带有 `.txid` 构建标识与内嵌 Base64 载荷的 LaunchAgent `.plist`；重启或定时触发时直接解码并管道喂给 `osascript`，规避静态脚本查杀。
3. **跨日延迟社工验密（1–8 分钟 + 22 小时二次弹窗）**：后门先在首轮 1–8 分钟内弹出假系统偏好密码框并用 `dscl authonly` 验证，若未得手或需刷新凭据，则在约 22 小时后及后续数日再次弹窗诱骗，降低与初始网页操作的联想度。
4. **高韧性链上 C2 与密码库打包外传**：依次轮询 4 个 Polygon RPC 端点读取链上最新 C2 域名（已观测 14 个轮换域名），将打包在 `/tmp` 的 ZIP 压缩包（含登录钥匙串、浏览器数据、LastPass 与 NordPass 凭据）外传。

## 3. 核心要点提炼

- **延迟 22 小时二次假密码弹窗极易骗过警觉用户**：将假密码弹窗与前一日的终端粘贴行为在时间上脱钩，使受害者误以为是正常的系统日常授权提示。
- **纯 `.plist` + Base64 管道 `osascript` 消除磁盘脚本特征**：静态文件扫描在磁盘上仅能看到 plist 属性表，必须结合运行时命令行与进程行为识别。
- **四节点 Polygon RPC 容错轮询保障存活**：单个 RPC 或 C2 域名被封堵后，链上修改一行配置即可令全网已感染 Mac 自动切换新回连域名。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：审计所有用户级 LaunchAgent `.plist` 中包含 `base64 -D`/`base64 --decode` 管道直连 `osascript` 的持久化条目，以及隐藏的 `.txid`/`.passphrase` 工件。
- **HSDR（高危行为动态审计）**：针对 `launchd` 周期性拉起 `osascript` 并随后调用 `dscl authonly` 或打包 `/tmp/*.zip` 外联陌生域名的行为建立跨天关联检测。
- **page-tagger（端侧界面意图分类）**：标记非用户主动打开“系统设置”却凭空弹出的仿冒系统密码授权窗，并在源头拦截浏览器 ClickFix 复制粘贴指引。
- **3B Agent（端侧多模态语义研判）**：当检测到无关联前台操作时突现延迟系统密码弹窗且父进程源自用户级 LaunchAgent，立即阻断输入并提示存在滞后型窃密后门。

## 5. 一手验证来源

- [Phexia macOS Stealer: ClickFix Chain Explained - Brandefense](https://brandefense.io/security-news/phexia-macos-clickfix-stealer-launchagent-polygon/)
