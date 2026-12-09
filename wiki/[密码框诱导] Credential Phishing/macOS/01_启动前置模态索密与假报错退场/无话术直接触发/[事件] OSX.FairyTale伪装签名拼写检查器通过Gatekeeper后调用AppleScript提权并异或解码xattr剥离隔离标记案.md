# [事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案

* **攻击类型**：签名恶意投放器（AppleScript 管理员提权弹窗诱导 + 异或混淆解码与 `xattr` 隔离位剥离绕过 XProtect）
* **活跃时间与地区**：2018 年初首次识别、2018 年 2 月 27 日一阶段签名、2018 年 8 月底样本上传 VirusTotal、2018 年 11 月 SentinelOne / Objective-See 披露 · 全球 macOS 用户 · 原文未披露具体感染规模，重点揭示高度模块化的推广计费归因（`setArgAffId`）与广告软件分发链
* **涉事软件与样本**：
  * 伪装应用：`SpellingChecker.app`（Bundle Identifier：`com.spelling.checker.Agent`，SHA-256：`4eaa4caea4ac543516ffc9954a901e8b8e8c623fcce48304ea74d7a74218683b`）
  * 签名信息：签发时间 `2018-02-27 23:34:43`，颁发机构 `Apple Root CA`，Team ID：`GH6658GP2D`，开发者 `Feliks Fedorovich`（后被 Apple 吊销，检测报错 `CSSMERR_TP_CERT_REVOKED`）；二阶段 `launchserviced` 另带不同开发者签名且残留调试权限 `com.apple.security.get-task-allow`
  * 恶意家族：`OSX.FairyTale`（联动投放 `Genieo` 变体 `LinqurySearch`、`MacSearch` 及重定向代理 `launchserviced`）
  * 载荷下载与重定向域名：`http://vision-set.download/files/launchserviced.zip`、商业落地页 `online-empire.co`、跳转链 `rdtrck2.com`、`bizprofits.go2cloud.org`、`tracklik.com`
  * 落盘与持久化路径：`/tmp/ot3497.zip`、`/tmp/LinqurySearch`、`/tmp/macsearch.app`、`~/Library/LaunchAgents/com.sysd.launchserviced.plist`、`~/Library/Application Support/com.sysd.launchserviced/launchserviced`、`~/Library/Caches/com.spelling.checker.Agent`（SQLite 数据库）、硬编码前缀数据文件 `840D2EBF08F9E4C880E5BE6919FB46EA`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页弹窗诱导下载带有效开发者签名的拼写检查工具

* **行为序列与强迫交互**：
  1. 攻击者沿用 macOS 广告软件常见社工手段，通过网页虚假弹窗或伪造软件更新提示诱导用户下载并运行 `SpellingChecker.app`。
  2. 该应用包持有由 `Feliks Fedorovich`（Team ID：`GH6658GP2D`）签发的有效 Apple Developer ID 签名，因此在证书被苹果吊销前，用户双击运行可直接绕过 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体网页弹窗文字，Objective-See 指出此类渠道通常依赖网页虚假弹窗或假更新/安装器进行诱导。

![阶段 1 实景（报告原图）：SpellingChecker.app 签名详情页，可见标识符 com.spelling.checker.Agent、Team ID GH6658GP2D 及开发者 Feliks Fedorovich 有效签名](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-6ff0524138_3bbe3e96.png)

#### 阶段 2：推广归因记录、联网校验与虚拟机/杀软对抗探测

* **行为序列与强迫交互**：
  1. 二进制 `SpellingChecker` 启动后，首先进入 `EntryPoint` 解析命令行参数，通过 `[Parameters setArgAffId:]` 记录推广渠道归因 ID（Affiliate ID）以便按安装量计费分账。
  2. 随后调用 `checkIC`（基于 `SCNetworkReachability` 框架）检测互联网连通性，并通过 `ioreg -l` 排查输出中是否含 `VirtualBox`、`Oracle`、`VMware`、`Parallels` 等虚拟化特征以及传统杀软进程文字列，一旦处于分析沙箱/虚拟机内即规避后续行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

#### 阶段 3：调用 AppleScript 弹出系统级管理员授权框诱骗提权

* **行为序列与强迫交互**：
  1. 确认运行在真实宿主环境后，程序调用 AppleScript 提权原语 `do shell script "%@" with administrator privileges`，触发 macOS 原生系统管理员认证弹窗。
  2. 受害者在系统标准密码框中输入管理员密码后，恶意安装器即获得高危特权用于后续系统属性修改与二阶段载荷部署。
* **真实诱骗原话 / 界面文案**：

> **【AppleScript 提权交互机制】**
> * 安装器执行 `do shell script "%@" with administrator privileges`，借原生系统授权框向受害者索要管理员密码（原文未摘录框内定制提示词）。

![阶段 3 实景（报告原图）：Hopper 反编译出的 +[Utils dec::] 解密函数伪代码，展示对 Base64 字符串解码后再按单字节密钥 0x30 执行循环异或还原恶意指令的逻辑](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-6ff0524138_4265524c.png)

#### 阶段 4：异或解码剥离隔离属性绕过 XProtect 并持久化劫持浏览器

* **行为序列与强迫交互**：
  1. 程序内置大量经 Base64 与单字节 `0x30` 异或加密的字符串（如 `H0VDQh9SWV4fSFFEREI=` 等），运行时由 `+[Utils dec::]` 动态解密出指令，调用 `xattr` 剥离二阶段下载文件的 `com.apple.quarantine` 隔离标记及 `kMDItemWhereFroms` 来源元数据，从而彻底绕过 macOS XProtect 查杀阻断。
  2. 从 `http://vision-set.download/files/launchserviced.zip` 拉取载荷（中间落盘 `/tmp/ot3497.zip`），依据内置通用 plist 模板写入 `~/Library/LaunchAgents/com.sysd.launchserviced.plist`（设定 `StartInterval` 为 3600 秒即每小时运行一次），将可执行体命名为极易与苹果原生服务混淆的 `launchserviced` 驻留于 `~/Library/Application Support/com.sysd.launchserviced/`。
  3. 同时向 `/tmp` 投放 `Genieo` 变体（`LinqurySearch`）及 `MacSearch`（`macsearch.app`）等广告软件；当 Safari 打开时，`launchserviced` 自动将浏览器经 `rdtrck2.com`、`bizprofits.go2cloud.org`、`tracklik.com` 等联盟跳转链重定向至 `online-empire.co` 变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **反分析与反检测混淆（`+[Utils dec::]`）**：
  * 所有敏感 Shell 指令、反杀软列表及持久化配置模板均采用「Base64 编码 + 单字节异或（密钥 `0x30`）」双层混淆存储，防止静态字符串扫描直接检出 `xattr`、`ioreg` 与 LaunchAgent 模板。
  * 动态进程监控 `ProcInfo` 捕获其虚拟机排查调用链：`/usr/sbin/ioreg -l` 配合 `grep -e VirtualBox -e Oracle -e VMware -e Parallels`。
* **通用可复用投放器特征**：
  * `EntryPoint` 与 `checkIC` 关键符号：
    ```objc
    if (arg0 == 0x2) {
        [Parameters setArgAffId:atoi(*(rsi + 0x8))];
    }
    ```
  * 安装器内置带占位符（`label`、`StartInterval`、`ProgramArguments`）的通用 LaunchAgent 属性列表模板，证明其面向多载荷分发设计而非单次硬编码工具。
* **残留取证痕迹与打包失误**：
  * 尽管攻击者利用 `xattr` 清除了下载文件的 `kMDItemWhereFroms` 属性，但系统缓存 `~/Library/Caches/com.spelling.checker.Agent` 中的 SQLite 数据库仍完整记录了 `launchserviced.zip` 的真实下载地址 `http://vision-set.download/files/launchserviced.zip`。
  * 二阶段 `launchserviced` 虽更换了另一开发者签名，但作者在编译导出时误留了调试权限 `com.apple.security.get-task-allow`，并在父目录写入以 `840D2EBF08F9E4C880E5BE6919FB46EA` 为前缀的单字节状态数据文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [On the Trail of OSX.FairyTale: Signed Installer Using AppleScript Escalation & xattr Bypass - SentinelOne](https://www.sentinelone.com/blog/trail-osx-fairytale-adware-playing-malware)
  * [The Mac Malware of 2018: SpellingChecker.app (FairyTale) Persistence Analysis - Objective-See](https://objective-see.org/blog/blog_0x3C.html)
