# [事件] HM Surf篡改Safari站点偏好库借浏览器私有TCC特权拉起微型窗口无弹窗静默抓拍摄像头与定位实证

* **攻击类型**：macOS 隐私授权（TCC）绕过与浏览器权限篡改（涉及 Privilege Escalation、Defense Evasion 与 Collection 战术阶段）
* **活跃时间与地区**：2024 年 9 月 16 日苹果在 macOS Sequoia 安全更新中修复 `CVE-2024-44133`，2024 年 10 月 17 日由微软威胁情报团队（Jonathan Bar Or / MSVR）公开披露 · 全球范围（macOS 桌面终端，微软 Defender 端侧行为监测亦发现流行威胁家族 `Adload` 存在疑似同类篡改浏览器偏好文件的在野活动） · 原文未披露具体感染设备总量或涉案金额
* **涉事软件与样本**：
  * **受影响核心目标与机制**：macOS 原生 Safari 浏览器（`com.apple.Safari`，持有 `com.apple.private.tcc.allow` 私有签名权限及 `flags=0x2000` 库校验）及 `~/Library/Safari/` 下受 TCC 保护的配置库（`PerSitePreferences.db`、`UserMediaPermissions.plist`、`History.db`、`Downloads.plist`、`AutoFillCorrections.db`）
  * **漏洞编号与概念验证代号**：`HM Surf` / `CVE-2024-44133`（微软研究团队构建的 HTTPS 验证页面及概念验证链）
  * **关联在野可疑样本（Adload）**：`/private/tmp/p`（SHA-256：`17e1b83089814128bc243315894f412026503c10b710c9c59d4aaf67bc209cb8`），父进程伪装路径 `/Users/<username>/Library/Application Support/.17066225541972342347/Services/com.BasicIndex.service/BasicIndex.service`（二阶段远端拉取域名 `api.inetprogress.com`，向本地 Chrome `Preferences` 注入 `hxxps://localhost:4444` 音视频白名单）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置载荷落地与瞄准 Safari 私有 TCC 豁免特权

* **行为序列与强迫交互**：
  1. 无特权恶意代码在 macOS 终端获取执行上下文后（在野遥测中微软亦捕获 `Adload` 关联进程驻留 `/private/tmp` 及隐蔽 `BasicIndex.service` 目录），将目标锁定于拥有高敏系统信任的原生 Safari 浏览器。
  2. Safari 因具备苹果签发的私有权限 `com.apple.private.tcc.allow`，可直接绕过系统级 TCC 对摄像头、麦克风、通讯录、截屏、下载目录与日历等资源的访问核查；同时因启用强运行时（Hardened Runtime）与库校验（`flags=0x2000`），攻击者无法直接向 Safari 进程注入恶意代码，遂转向篡改其本地配置文件。
* **真实诱骗原话 / 界面文案**：原文未披露前置落地阶段具体社工话术。

#### 阶段 2：临时重设主目录剥离目录保护并覆写站点偏好库

* **行为序列与强迫交互**：
  1. 攻击者利用 macOS 目录服务配置切换机制（在 macOS Sonoma 中该操作无需 TCC 授权）临时修改当前用户主目录路径，使原始 `~/Library/Safari` 目录脱离 TCC 保护边界。
  2. 随后恶意程序直接读取或覆写用户真实主目录下的敏感文件，包括修改 `PerSitePreferences.db` 并将攻击者控制的 HTTPS 域名设为摄像头、麦克风、文件下载与地理位置的“全允许”状态，最后恢复原主目录路径令 Safari 加载已篡改配置（类似地，在野 `Adload` 遥测亦观测到篡改本地 Chrome `Preferences` 音视频白名单的行为）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱骗文案（全程在后台篡改配置以消除前台授权询问）。

#### 阶段 3：隐蔽拉起微型 Safari 窗口零弹窗静默采集音视频与定位

* **行为序列与强迫交互**：
  1. 攻击程序以极小尺寸启动 Safari 窗口以降低用户视觉察觉概率，并自动加载托管有媒体与定位采集脚本的攻击者 HTTPS 网页。
  2. 由于系统认为 Safari 本身持有私有 TCC 豁免权，且 Safari 自身按源管理的 `PerSitePreferences.db` 已被预先置为允许，整个过程完全绕过操作系统 TCC 同意弹窗与浏览器站点确认弹窗，静默完成摄像头拍图/录像、麦克风录音及设备地理位置获取，亦可同时窃取 `History.db` 浏览记录等本地敏感文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击核心在于彻底绕过一切系统与浏览器同意交互框）。

![阶段 3 实景（报告原图）：Safari 签名与私有 TCC 授权清单（com.apple.private.tcc.allow 豁免列表）](../../assets/report_screenshots/p1_perm/www-microsoft-com-1bfb1ab2d6_d5ace373.png)

#### 阶段 4：系统容器隔离修复与端侧行为监测拦截

* **行为序列与强迫交互**：
  1. 苹果在 macOS Sequoia 安全更新中引入受系统完整性策略（SIP）保护的新 App Group 容器 API 对 Safari 敏感配置实施强制隔离，从根源阻断外部进程篡改 `PerSitePreferences.db`；第三方浏览器（如 Chromium）亦向 `os_crypt` 等保护机制演进。
  2. 终端防御引擎（如 Microsoft Defender for Endpoint）通过监测非浏览器进程修改 Safari/Chrome 私有偏好文件、异常变更用户主目录及异常脚本拉取链，在未打补丁终端上拦截此类 TCC 旁路企图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **特权边界与关键本地配置文件**：`com.apple.Safari` 持有 `com.apple.private.tcc.allow`（覆盖 `kTCCServiceAddressBook`、`kTCCServiceCamera`、`kTCCServiceMicrophone`、`kTCCServiceScreenCapture`、`kTCCServiceSystemPolicyDownloadsFolder` 等服务）与 `flags=0x2000` 库校验；Safari 在本地依据 `PerSitePreferences.db` 与 `UserMediaPermissions.plist` 维护 HTTPS 站点级授权策略，而非像第三方浏览器那样首先触发应用级系统 TCC 同意弹窗。
* **关联 `Adload` 遥测的并发对抗特征**：围绕样本 `17e1b83089814128bc243315894f412026503c10b710c9c59d4aaf67bc209cb8`，端侧行为链涵盖系统版本与 UID 侦察、通过 AppleScript 验证所窃取的用户管理员凭据有效性、以 Base64 编码的 Shell 通道拉取并执行二阶段远端脚本，以及向第三方浏览器配置文件注入受控音视频白名单，体现出桌面广告木马向系统隐私权限旁路演进的趋势。
* **防御检测重点**：对非浏览器原生二进制发起的目录服务主路径变更、`~/Library/Safari` 与 Chrome `Preferences` 等隐私策略库的非授权写入，以及后台拉起异常小尺寸浏览器实例访问媒体设备接口的行为实施高危关联阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New macOS Vulnerability 'HM Surf' Bypasses TCC via Safari PerSitePreferences to Access Camera and Mic](https://www.microsoft.com/en-us/security/blog/2024/10/17/new-macos-vulnerability-hm-surf-could-lead-to-unauthorized-data-access)
