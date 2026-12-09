# [事件] Black Hat USA 20+ Ways to Bypass macOS Privacy深入拆解TCC数据库、com.apple.macl用户意图标记与插件继承私有Entitlements机制

* **攻击类型**：高危权限诱导与系统隐私边界绕过 · macOS TCC（Transparency, Consent, and Control）与 `com.apple.macl` 绕过（插件上下文权限继承、进程注入、磁盘挂载覆盖、合法应用文件迁移滥用与未受保护缓存信息泄露）
* **活跃时间与地区**：2021 年 8 月公开披露（Black Hat USA 2021，研究人员 Wojciech Reguła & Csaba Fitzl） · 全球 macOS 终端（跨越 Catalina 至 Monterey 版本周期） · 披露 20+ 种 TCC 绕过技术及多项已编号高危漏洞（含 `CVE-2020-27937`、`CVE-2020-29621`、`CVE-2020-10006`、`CVE-2020-24259`、`CVE-2020-9771`、`CVE-2021-1784`、`CVE-2021-30751`、`CVE-2020-9963`、`CVE-2021-1803`、`CVE-2021-1781`、`CVE-2021-30750`）
* **涉事软件与样本**：受影响的 Apple 系统组件与第三方应用包括 `tccd`（TCC daemon）、Directory Utility、`coreaudiod`、`xsanctl`、`mount_apfs`、`Notes.app`、App Translocation（`libsecurity_translocate` / `/usr/libexec/lsd` / `com.apple.security.translocation`）、Firefox（0day / won't fix）、StreamLabs OBS（0day / won't fix）、Signal（`CVE-2020-24259`）、SnagIt、Electron 框架应用；涉及系统数据库 `/Library/Application Support/com.apple.TCC`、`~/Library/Application Support/com.apple.TCC`、扩展属性 `com.apple.macl`、`/Library/Audio/Plug-Ins/HAL/`、`$TMPDIR/AppTranslocation/d/d/`、`knowledgeC.db`、`UITextInputContextIdentifiers.plist`、`CircleCache.plist`、`com.apple.identityservices.idstatuscache.plist` 及 Quarantine 数据库

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：规避正面授权触发与寻找信任代理载体

* **行为序列与强迫交互**：
  1. 恶意程序在 macOS 上规避直接请求访问 Desktop、Documents 等受 TCC 保护路径，以避免内核向 `tccd` 发起鉴权并弹出可疑隐私授权提示，或绕过不可由普通进程增删的沙箱用户意图扩展属性 `com.apple.macl`（含 Header 与 UUID）。
  2. 攻击者转向盘点本机已持有的可加载外部插件的 Apple 系统应用、存在注入豁免（如 `com.apple.security.get-task-allow`）或默认可注入的第三方 Electron 应用（如 Firefox、StreamLabs OBS、Signal、SnagIt），以及具备特殊文件操作行为的原生应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借插件加载、进程注入或文件系统特性进入可信上下文

* **行为序列与强迫交互**：
  1. **插件上下文继承（`CVE-2020-27937` / `CVE-2020-29621`）**：在 `CVE-2020-27937` 中，将 Directory Utility 复制至不受 SIP 保护的路径并向其注入恶意插件；在 `CVE-2020-29621` 中，构造扩展名为 `.driver` 的恶意 macOS bundle 并植入 `/Library/Audio/Plug-Ins/HAL/`。
  2. **第三方与特权进程注入（`CVE-2020-10006` / `CVE-2020-24259`）**：利用 `xsanctl` 或已被用户手动授予 TCC 权限的第三方应用（如 Electron 应用、Firefox 等）的动态注入缺陷，将代码注入目标进程地址空间。
  3. **挂载覆盖与本地数据库篡改（`CVE-2020-9771` / `CVE-2021-1784`）**：准备包含伪造权限记录的 `TCC.db` 磁盘镜像并挂载覆盖 `~/Library/Application Support/com.apple.TCC`（`CVE-2021-1784`），或利用 `mount_apfs` 配合 `noowners` 选项挂载 APFS 快照至自定义路径（`CVE-2020-9771`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发鉴权绕过或滥用合法应用文件迁移机制

* **行为序列与强迫交互**：
  1. **插件继承主程序 Entitlements**：由于 `tccd` 仅校验宿主主可执行文件的代码签名要求与私有 TCC entitlements，且插件运行于宿主上下文，重启 `coreaudiod` 或修改 `NFSHomeDirectory` 后重启 `tccd`（加载伪造 `TCC.db`）即可触发无弹窗放行。
  2. **合法应用搬运滥用（`CVE-2021-30751` / App Translocation）**：利用 `Notes.app` 打开受保护文件时会自动将其附加到未受保护备忘录的特性（`CVE-2021-30751`）实现数据迁出；或对 `Library` 目录添加 Quarantine 属性并调用 `com.apple.security.translocation` XPC 服务，借助 NULLFS 挂载将 `Library` 映射至 `$TMPDIR/AppTranslocation/d/d/Library` 从而直接读取全部受保护文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免弹窗读取 TCC 受保护文件与旁路信息收割

* **行为序列与强迫交互**：
  1. 攻击者在宿主权限掩护或伪造的 `TCC.db` / NULLFS 映射下，零弹窗读取 Desktop、Documents 及多用户受保护文件。
  2. 即使不突破正面 TCC 拦截，攻击者也可直接通过 `/usr/bin/grep` 检索未受保护的系统数据库与缓存文件窃取隐私，包括 QuickLook 缩略图库（`CVE-2020-9963`）、CloudDocs 数据库（`CVE-2021-1803`）、`UITextInputContextIdentifiers.plist`（`CVE-2021-1781`）、`com.apple.identityservices.idstatuscache.plist`、Recents 数据库（`CVE-2021-30750`）、`CircleCache.plist`、`knowledgeC.db`（完整 iMessage 与联系人）以及被 Apple 标记为 WON'T FIX 的 Quarantine 数据库（完整下载历史）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **TCC 与用户意图底层数据结构**：
  * TCC 权限存储于系统级 `/Library/Application Support/com.apple.TCC` 与用户级 `~/Library/Application Support/com.apple.TCC` SQLite3 数据库。
  * `com.apple.macl` 扩展属性包含 Header 与 UUID，由 Sandbox 内核扩展维护，禁止用户态或 root 直接增删。
* **关键绕过载体与漏洞矩阵**：
  * **插件/注入向量**：`CVE-2020-27937`（Directory Utility 复制 + 修改 `NFSHomeDirectory` 重载 `tccd`）、`CVE-2020-29621`（`/Library/Audio/Plug-Ins/HAL/*.driver` + 重启 `coreaudiod`）、`CVE-2020-10006`（注入 `xsanctl`，利用 `com.apple.security.get-task-allow`）。
  * **挂载与 Translocation 向量**：`CVE-2020-9771`（`mount_apfs` `noowners` 快照挂载，后修复为需 Full Disk Access）、`CVE-2021-1784`（镜像挂载覆盖 `~/Library/Application Support/com.apple.TCC`）、App Translocation（`libsecurity_translocate` / `/usr/libexec/lsd` / `com.apple.security.translocation` XPC NULLFS 挂载 `Library` 至 `$TMPDIR/AppTranslocation/d/d/Library`）。
* **隐私信息泄露文件路径清单**：`QuickLook` 缩略图库、`CloudDocs` 数据库、`UITextInputContextIdentifiers.plist`、`com.apple.identityservices.idstatuscache.plist`、`Recents` 数据库、`CircleCache.plist`、`knowledgeC.db` 与 `Quarantine` 数据库。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [20+ Ways to Bypass Your macOS Privacy Mechanisms - Black Hat USA](https://i.blackhat.com/USA21/Wednesday-Handouts/US-21-Regula-20-Plus-Ways-to-Bypass-Your-macOS-Privacy-Mechanisms.pdf)
