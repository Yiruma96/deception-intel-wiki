# [sample] APT_XslCmd_AccessibilityRelay_1db30d5b（FireEye 披露 macOS APT 后门 XslCmd：辅助功能探测、键录截屏与翻译服务中继 C2）

* **攻击类型**：APT 定向 macOS 间谍后门（辅助功能探测与击键/屏幕监控 · 滥用在线翻译代理 URL 隐蔽中继 C2）
* **活跃时间与地区**：2014 年 9 月由 FireEye 首次公开披露 `OSX.XslCmd`（从传统 Windows 后门移植至 OS X 平台） · 定向间谍渗透目标 · 实测三架构 Universal Fat Mach-O 体积 `345,360` 字节（同时兼容 `ppc`、`x86_64` 与 `i386` 架构）
* **涉事软件与样本**：
  * **恶意家族**：`OSX.XslCmd`
  * **载体形态与签名**：`Mach-O Universal Fat` 三架构可执行文件（`ppc` / `x86_64` / `i386`，`345,360` 字节；无 Apple 代码签名，无 Entitlements）
  * **隐蔽中继与配置模板**：滥用 Google Translate（`http://translate.google.com/translate?prev=hp&hl=en&js=n&u=%s?%d&sl=es&tl=en`）与 Yahoo Babelfish（`http://babelfish.yahoo.com/translate_url?doit=done&tt=url&intl=1&fr=bf-home&trurl=%s?%d&lp=en_fr&btnTrUrl=Translate`）翻译服务代理 URL 掩护 C2 通信，并含测试/配置模板 `http://1234/config.htm`
  * **高危系统调用与路径**：辅助功能全局状态文件 `/var/db/.AccessibilityAPIEnabled`、全局键盘事件监听 `_CGEventTapCreate` / `_CGEventKeyboardGetUnicodeString`、窗口与屏幕截取 `_CGWindowListCreateImage` / `screencapture`、LaunchAgents 持久化 `/Library/LaunchAgents/` 与 `launchctl load %s`
  * **SHA-256 哈希**：
    * 主载荷 `XslCmd`：`1db30d5b2bb24bcc4b68d647c6a2e96d984a13a28cc5f17596b3bfe316cca342`
    * 原始归档 `XslCmd.zip`：`8460655b098012322ac623c454b10554696032a2ee329d17dd4ceafe8a58bea1`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.XslCmd_1db30d5b2bb2_XslCmd.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.XslCmd_1db30d5b2bb24bcc.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递与三架构通用二进制落地

* **行为序列与强迫交互**：
  1. **定向投递未签名后门**：攻击者将未签名的 `XslCmd` 可执行文件作为定向后门植入目标 macOS 主机（涵盖老旧 PowerPC 与现代 Intel 32/64 位终端）。
  2. **多架构兼容执行**：二进制采用三架构 Universal Fat 封装（魔数 `cafebabe00000003`，包含 `ppc`、`x86_64` 与 `i386` 切片），确保在不同年代的 macOS 设备上均可直接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本实样为植入阶段后门二进制，未包含前端投递文档）。

#### 阶段 2：系统版本侦察与 `LaunchAgents` 持久化

* **行为序列与强迫交互**：
  1. **主机系统信息采集**：后门执行系统命令 `sw_vers -productName > /tmp/osname.log` 与 `sw_vers -productVersion > /tmp/osver.log` 探测 OS X 产品名称及版本号，并结合 `_sysctl` 获取宿主机基础配置。
  2. **LaunchAgents 驻留写入**：在 `/Library/LaunchAgents/` 目录生成 Apple plist 配置文件，随后调用 `launchctl load %s` 挂载守护作业，建立跨重启持久化能力；日志暂存路径指向 `/Library/Logs/BackupData`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：辅助功能权限探测（`/var/db/.AccessibilityAPIEnabled`）

* **行为序列与强迫交互**：
  1. **检测系统辅助功能开关状态**：二进制内嵌 `/var/db/.AccessibilityAPIEnabled` 路径及系统偏好设置权限标识 `system.preferences`，用于在启动键盘记录等监听模块前确认宿主机辅助功能 API 是否已处于启用状态。
  2. **关联引导交互背景**：依据 FireEye 家族公开报告，当系统未启用辅助功能权限时，该家族配套流程会引导受害者在「系统设置 → 隐私与安全性 → 辅助功能」中开启相应授权开关，为底层事件监听铺平权限障碍（注：该 Mach-O 二进制自身未内嵌独立前端弹窗文案）。
* **真实诱骗原话 / 界面文案**：原文及实样未披露本阶段弹窗逐字话术（二进制仅包含 `/var/db/.AccessibilityAPIEnabled` 与 `system.preferences` 权限探测字符串）。

#### 阶段 4：击键监听、定时截屏与翻译代理中继 C2 回传

* **行为序列与强迫交互**：
  1. **全局击键记录与窗口标题采集**：获取权限后调用 CoreGraphics 底层接口 `_CGEventTapCreate` 注入事件分流器并利用 `_CGEventKeyboardGetUnicodeString` 还原用户输入按键字符，同时通过 `_CGWindowListCopyWindowInfo` 与 `_kCGWindowOwnerName` 捕获当前焦点窗口所属应用名。
  2. **定时桌面截屏落地**：除调用 `_CGWindowListCreateImage` 抓图外，后门还直接拼接调用系统命令 `screencapture -mx %s/%s_%04d%02d%02d_%02d%02d_%02d.png` 静音（`-x`）抓取主屏幕（`-m`）并按年月日时分秒命名保存为 PNG 文件，同时支持通过 `_system` / `_system$UNIX2003` / `_execve` 执行任意远程 Shell 指令。
  3. **借助合法翻译服务隐藏 C2 通信**：为规避企业网关与出站审计对陌生 C2 域名的拦截，后门将 C2 请求 URL 包装进 Google Translate（`translate.google.com/translate?...`）及 Yahoo Babelfish（`babelfish.yahoo.com/translate_url?...`）网页翻译跳转接口，伪造 `Referer: http://%s/%s` 与 `<frame src="/translate_p?` 解析逻辑，借合法翻译站点流量中继完成指令收发与数据回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Universal Fat 三架构未签名 Mach-O 与导入框架（实样 `XslCmd` `345,360` 字节实测）**：
  * 文件头魔数 `cafebabe00000003`（涵盖 `ppc`、`x86_64`、`i386` 三个切片），未包含任何 Apple 代码签名与 Entitlements，链接以下系统及私有框架：
    ```text
    /System/Library/Frameworks/CoreFoundation.framework/Versions/A/CoreFoundation
    /System/Library/Frameworks/Foundation.framework/Versions/C/Foundation
    /System/Library/Frameworks/AppKit.framework/Versions/C/AppKit
    /System/Library/Frameworks/SecurityFoundation.framework/Versions/A/SecurityFoundation
    /System/Library/Frameworks/SystemConfiguration.framework/Versions/A/SystemConfiguration
    /System/Library/PrivateFrameworks/Admin.framework/Versions/A/Admin
    /System/Library/Frameworks/CoreServices.framework/Versions/A/CoreServices
    /System/Library/Frameworks/ApplicationServices.framework/Versions/A/ApplicationServices
    ```
* **键录、截屏、侦察与持久化明文锚点**：
  * 二进制内嵌核心监视与命令执行符号及格式化命令模板：
    ```text
    _CGEventTapCreate
    _CGEventKeyboardGetUnicodeString
    _CGWindowListCopyWindowInfo
    _CGWindowListCreateImage
    _kCGWindowOwnerName
    _sysctl
    _system$UNIX2003
    /var/db/.AccessibilityAPIEnabled
    system.preferences
    sw_vers -productVersion > /tmp/osver.log
    sw_vers -productName > /tmp/osname.log
    screencapture -mx %s/%s_%04d%02d%02d_%02d%02d_%02d.png
    /Library/LaunchAgents/
    launchctl load %s
    /Library/Logs/BackupData
    ```
* **在线翻译服务隐蔽中继 URL 模板**：
  * 载荷通过格式化字符串将 C2 地址嵌套为待翻译网页参数，借助合法翻译页面代理回传：
    ```text
    http://translate.google.com/translate?prev=hp&hl=en&js=n&u=%s?%d&sl=es&tl=en
    <frame src="/translate_p?
    http://babelfish.yahoo.com/translate_url?doit=done&tt=url&intl=1&fr=bf-home&trurl=%s?%d&lp=en_fr&btnTrUrl=Translate
    Referer: http://%s/%s
    CONNECT %s:%d HTTP/1.0
    http://1234/config.htm
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FireEye Threat Research: Forced to Adapt: XslCmd Backdoor Now on OS X（本地实样归档附带链接）](https://www.fireeye.com/blog/threat-research/2014/09/forced-to-adapt-xslcmd-backdoor-now-on-os-x.html)
  * [VirusTotal: OSX.XslCmd 样本分析页（本地实样归档附带链接）](https://www.virustotal.com/#/file/1db30d5b2bb24bcc4b68d647c6a2e96d984a13a28cc5f17596b3bfe316cca342/)
* **真实下载样本**：
  * `OSX.XslCmd`（`XslCmd/XslCmd`）| SHA-256：`1db30d5b2bb24bcc4b68d647c6a2e96d984a13a28cc5f17596b3bfe316cca342`（归档 `XslCmd.zip` SHA-256：`8460655b098012322ac623c454b10554696032a2ee329d17dd4ceafe8a58bea1`）| 来源：`Objective-See` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.XslCmd_1db30d5b2bb2_XslCmd.zip`；解包实体：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.XslCmd_1db30d5b2bb24bcc.bin`
