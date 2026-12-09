# [事件] 苹果官方发布macOS Tahoe 26.7安全内容公告HT149042（2026-10）：多漏洞权限边界与终端合规补丁总基线

* **攻击类型**：权限与隐私边界绕过 · 沙箱逃逸与网络共享/近场攻击（维护分支安全基线公告）
* **活跃时间与地区**：2026 年 9 月 14 日发布 macOS Tahoe 26.7，2026 年 10 月 19 日与 10 月 26 日分批增补更新公告 HT149042 · 全球 macOS Tahoe 26 存量终端 · 公告共收录 178 项独立 CVE 修复条目
* **涉事软件与样本**：受影响平台为 macOS Tahoe 26；核心修复组件与代表性 CVE 包括：Keychain 与凭据边界（`Keychain Access` `CVE-2026-84556`、`configd` `CVE-2026-86907`、`Apple Account` `CVE-2026-20683`）、TCC 与隐私偏好（`TCC` `CVE-2026-84527`、`CoreServices` `CVE-2026-84574`、`Multi-Touch` `CVE-2026-65372`、`CoreMotion` `CVE-2026-43737`、`WindowServer` `CVE-2026-65379`）、沙箱与文件权限（`libxpc` `CVE-2026-84577`、`CUPS` `CVE-2026-84541`、`AppleMobileFileIntegrity`/`CoreTypes` `CVE-2026-65381`、`quarantine` `CVE-2026-84580`/`CVE-2026-84578`、`Sandbox` `CVE-2026-65392`、`File Bookmark` `CVE-2026-43785`）、Gatekeeper 绕过（`autofs` `CVE-2026-84570`、`copyfile` `CVE-2026-65399`、`CoreServices` `CVE-2026-28899`、`Kernel` `CVE-2026-65369`）、网络共享与近场蓝牙（`DesktopServices` `CVE-2026-84579`、`autofs` `CVE-2026-84568`、`WebDAV` `CVE-2026-65374`、`Screen Sharing Server` `CVE-2026-65400`、`Bluetooth` `CVE-2026-84547`/`CVE-2026-65414`、`Core Bluetooth` `CVE-2026-86919`）（本案为官方安全公告，无在野恶意样本或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：存量 Tahoe 26 分支未修补暴露面

* **行为序列与强迫交互**：
  1. 因业务软件兼容性暂未跨大版本升级至 Golden Gate 27 的 macOS Tahoe 26 终端，持续暴露于多项已公开的 Gatekeeper、TCC、Keychain、沙箱及网络共享边界漏洞。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Gatekeeper 绕过、网络共享触发与近场渗透

* **行为序列与强迫交互**：
  1. 攻击者可借助归档隔离绕过或逻辑校验缺陷规避 Gatekeeper 检查（`copyfile` `CVE-2026-65399`、`autofs` `CVE-2026-84570`、`CoreServices` `CVE-2026-28899`、`Kernel` `CVE-2026-65369`）。
  2. 打开引用网络共享的文件可导致意外软件执行（`DesktopServices` `CVE-2026-84579`），连接恶意 `WebDAV`/`SMB`/`autofs` 服务器或处于物理近场的蓝牙攻击者（`Bluetooth` `CVE-2026-84547`、`Core Bluetooth` `CVE-2026-86919`）亦可触发内存破坏或任意代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：沙箱逃逸与 Keychain/TCC 敏感数据窃取

* **行为序列与强迫交互**：
  1. 本地恶意进程可利用 `libxpc`（`CVE-2026-84577`）、`AppleMobileFileIntegrity`/`CoreTypes`（`CVE-2026-65381`）或 `quarantine` 缺陷突破沙箱隔离，或借 `CUPS`（`CVE-2026-84541`）、`APFS`、`File Bookmark`、`StorageKit` 校验缺陷读写受限文件。
  2. 攻击者还可利用 `CoreServices`（`CVE-2026-84574`）、`TCC`（`CVE-2026-84527`）、`Keychain Access`（`CVE-2026-84556`）及 `WindowServer`（`CVE-2026-65379`）等权限与状态缺陷绕过隐私偏好或未授权读取凭据与安全输入状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Tahoe 26.7 维护分支补丁收敛

* **行为序列与强迫交互**：
  1. Apple 通过 macOS Tahoe 26.7 将上述多组件访问控制、日志脱敏、路径校验与内存边界修复同步合入 Tahoe 26 维护分支，使终端无需等待跨大版本迁移即可快速闭合核心权限缺口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [About the security content of macOS Tahoe 26.7 (HT149042) - Apple Support](https://support.apple.com/en-us/149042)
