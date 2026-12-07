# SentinelOne盘点macOS威胁常用20类离地工具与技战术（2026-07）：osascript假密码弹窗与持久化诱导面综述

- **追踪批次**：`Hop-194B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-07-17
- **§0 准入自检**：具备完整App/界面诱骗环节（系统梳理macOS攻击者高频滥用的20类系统内置离地工具，重点解析/usr/bin/osascript执行AppleScript构造高仿原生系统密码框诱导输入管理员凭据及配套MITRE ATT&CK T1027编译执行与持久化链），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

SentinelOne Labs于2026年7月发布《20 Common Tools & Techniques Used by macOS Threat Actors & Malware》技术综述，系统盘点了macOS恶意软件与攻击团伙在实战中最常滥用的20类原生离地（Living-off-the-Land, LOTL）工具与技战术。其中，`/usr/bin/osascript`作为跨家族高频核心工具，不仅被用于执行混淆AppleScript载荷（关联MITRE ATT&CK `T1027`），更广泛被AMOS、MacSync、Poseidon等窃密木马用于直接调用`display dialog ... with hidden answer`弹出与原生macOS几乎无异的假系统管理员密码对话框，诱骗用户输入登录密码以解锁钥匙串、提权并部署持久化LaunchAgent。

## 2. 端侧四阶段交互链

1. **假安装器或ClickFix触发初始执行**：攻击者借伪装DMG安装包或ClickFix终端命令诱导受害者在macOS本地触发初始脚本或载荷。
2. **调用`/usr/bin/osascript`弹出高仿系统密码框**：恶意进程利用系统自带`osascript`渲染带有系统图标与伪造“安装辅助组件/系统更新需要密码”话术的隐藏输入对话框。
3. **本地校验密码并解锁敏感凭据库**：结合`dscl`验证密码正确性（错误则循环弹窗直至成功），随即利用窃取的登录密码读取钥匙串、浏览器数据与敏感文件。
4. **滥用原生工具完成打包外传与持久化**：联合`curl`、`zip`/`ditto`、`launchctl`等macOS原生LOTL工具完成数据外泄与开机自启持久化。

## 3. 核心要点提炼

- 归纳了macOS端侧攻防的共性本质：攻击者极少依赖昂贵0day，而是高频组合`osascript`、`curl`、`dscl`、`launchctl`等原生系统工具完成界面诱导与窃密闭环。
- `/usr/bin/osascript`发起包含`with hidden answer`或`display dialog`且紧随`dscl -authonly`密码校验的调用序列，是识别假系统密码框的黄金端侧特征。
- 面向原生LOTL工具建立进程父子链与命令行语义基线，可一次性覆盖绝大多数macOS窃密木马家族。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非系统信任路径或未公证进程派生`/usr/bin/osascript`弹窗请求密码的行为实施Endpoint Security级实时拦截。
- **HSDR（端侧行为检测）**：建立“`osascript`命令行包含`display dialog`与`hidden answer` -> 短时间内触发`dscl`密码校验或读取`login.keychain-db` -> `curl`外传ZIP”的通用窃密检测链。
- **page-tagger（界面语义识别）**：区分原生系统鉴权框架（`SecurityAgent`）与`osascript`/第三方进程自绘的仿冒密码输入框，对后者标注高危钓鱼风险。
- **3B Agent（端侧智能决策）**：捕获非`SecurityAgent`进程弹出要求输入Mac登录密码的对话框时立即拦截并提示“该密码框由第三方脚本伪造，切勿输入密码”。

## 5. 一手验证来源

- [20 Common Tools & Techniques Used by macOS Threat Actors & Malware - SentinelOne Labs](https://www.sentinelone.com/labs/20-common-tools-techniques-used-by-macos-threat-actors-malware/)
