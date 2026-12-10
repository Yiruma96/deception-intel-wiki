# [sample] OSX_Proton_HandBrake_061f0563（仿冒 HandBrake 更新组件伪造授权窗口骗取 root 密码并窃取多浏览器与加密钱包凭据案）

* **攻击类型**：密码框诱导 / macOS 供应链仿冒更新器假授权窗口索密与多源凭据窃密
* **活跃时间与地区**：历史在野样本（Objective-See 样本池收录；具体活跃地区与感染总量未在样本档案中披露）
* **涉事软件与样本**：仿冒开源视频转码软件 `HandBrake`（`Proton.B/activity_agent.app` 伪造 `CFBundleIdentifier=fr.handbrake.activity_agent` 且 `LSUIElement=True`；`Proton.C/Updater.app` 暴露编译路径 `/Users/user/Desktop/cfgen/com.Eltima.UpdaterAgent/...`）；签名状态 `无签名`；恶意家族 `OSX.Proton`；高危行为涉及自建 `AuthorizationWindow` 索取管理员/root 密码、`sudo -S` 提权、`LaunchAgent`/`LaunchDaemon` 持久化、`curl -s -o /tmp/upd.zip %@` 二阶段拉取、Firefox（`mozilla.sh` 解析 `profiles.ini` 与 `cookies.sqlite`）/ Chrome（`Login Data`、`Cookies`、`Bookmarks`、`Web Data`、`History`）/ Safari（`History.db`、`Bookmarks.plist`、`Form Values`）浏览器凭据、macOS 钥匙串及 Electrum / Bitcoin（`~/.electrum/wallets`、`~/Library/Application Support/Bitcoin/wallet.dat`）加密钱包，以及 `PTPusher` 与 `RNEncryptor` 加密实时回传；核心载荷 SHA-256 `061f056338e00d38cdfb6b1f40d8e4f8d3f1d7214f6d9a48d0d91d766b7574b7`（`Proton/Proton.C/Updater.app/Contents/MacOS/Updater`，724,696 字节）；归档包 `Proton.zip` SHA-256 `73983011a961fcbdff5682986a3f871b6c1638fdc088edd21e368ba16912c7f5`（62,566,185 字节，含 28 项）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Proton_061f056338e0_Proton.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Proton_061f056338e00d38.bin`（已解包本地实样路径 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\061f056338e00d38\inner_extracted\061f0563_Updater`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链镜像仿冒投递与 `HandBrake` 组件伪装

* **行为序列与强迫交互**：
  1. 攻击者篡改或仿冒 HandBrake 官方镜像下发含有恶意组件的 `Handbrake.dmg`（本地 `Proton.zip` 归档解包共 28 项成员，包含 `Handbrake.dmg`、`Proton.B/activity_agent.app`、`Proton.C/Updater.app`、`mozilla.sh`、`pyDes.py`、`cb.py` 等）。
  2. 其中 `activity_agent.app/Contents/Info.plist` 将 `CFBundleIdentifier` 伪装为 `fr.handbrake.activity_agent` 并置 `LSUIElement=True` 隐藏 Dock 图标；`Updater.app` 沿用正版应用名称与更新器外观，实为无签名 `x86_64` Mach-O。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动首屏弹出自建 `AuthorizationWindow` 假授权框骗取管理员密码

* **行为序列与强迫交互**：
  1. 恶意 `Updater` 启动后不调用 macOS 原生授权框架（符号表无 `_Authorization*` 导入），而是通过自建 ObjC 窗口类 `AuthorizationWindow` 在前台弹出仿系统管理员授权样式的模态对话框。
  2. 对话框谎称 HandBrake 更新或安装需要管理员/root 密码，诱导用户输入系统开机密码并点击「安装 / 好」；在同族动态行为中，即便用户点击「取消」，木马仍可在当前用户权限下继续执行窃密流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（同族动态行为参照）】**
> * 弹窗借用 HandBrake 官方图标与系统管理员授权外观，提示「HandBrake 需要管理员权限以完成更新/安装」，下方附密码输入框及「安装 / 好」与「取消」按钮（注：二进制字符串节选中未直接暴露逐字弹窗正文）。

![阶段 2 实景（同行为序列真实权限弹窗参照）：灰色系统弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：多浏览器凭据、加密货币钱包与系统钥匙串收割

* **行为序列与强迫交互**：
  1. `Updater` 导入 `NSTask`、`NSWorkspace` 与 `NSWorkspaceDidActivateApplicationNotification`，用于执行命令及监听前台活跃应用切换以触发针对性窃密。
  2. 在二进制字符串中直接检出二阶段下载命令 `cd /tmp; curl -s -o /tmp/upd.zip %@`，并锁定三大浏览器敏感库路径：Chrome（`Login Data`、`Cookies`、`Bookmarks`、`Web Data`、`History`）、Safari（`History.db`、`Bookmarks.plist`、`Form Values`）以及 Firefox Profiles（`cookies.sqlite`），同时内联链接 `libsqlite3` 直接读取 SQLite 数据库。
  3. 归档内附带独立脚本 `Resources/mozilla.sh`，专门定位 `~/Library/Application Support/Firefox/profiles.ini` 并遍历全部配置目录批量提取 Firefox 登录库与 Cookie；二进制同时检索 `~/.electrum/wallets` 与 `~/Library/Application Support/Bitcoin/wallet.dat`（含 `<wallet id="%d">` XML 模板）窃取加密钱包。
  4. 在同族完整动态行为中，恶意体利用骗取的管理员密码通过 `sudo -S` 提权转储 macOS 钥匙串并写入 `LaunchAgent`/`LaunchDaemon` 实现持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密实时回传与前台假“版本不兼容”报错退场掩护

* **行为序列与强迫交互**：
  1. 归档包含 `pyDes.py`、`cb.py` 配置加密/回调脚本，二进制内部包含 `RNEncryptor`/`RNDecryptor` 加解密组件及 `PTPusher*`/`PTBlockEventListener`（Pusher 实时通信通道），将窃取的凭据与钱包数据加密回传至 C2。
  2. 后台窃密完成后，同行为序列样本常在前台故意弹出伪造的“文件因兼容性问题无法打开/缺少组件”错误提示页面，让受害者误以为软件在当前系统无法正常运行而放弃排查。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错界面文案】**
> * `"The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the 'Compatibility Wizard' with ▶ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（同序列参照页文案：谎称文件因缺少组件或扩展导致兼容性问题无法打开，诱导按键启动向导）

![阶段 4 实景（同行为序列真实退场报错页参照）：白底提示页面顶部提示点击按钮继续，正文称文件因兼容性问题无法打开、缺少组件或扩展，并诱导按快捷键启动 Compatibility Wizard](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与构建溯源线索**：
  * 本地核验实体 `061f0563_Updater`（归档路径 `Proton/Proton.C/Updater.app/Contents/MacOS/Updater`）体积 `724,696` 字节，Magic 为 `cffaedfe`（`x86_64` Mach-O），`bin_certs` 为空（无代码签名）。
  * 二进制内暴露开发编译路径 `/Users/user/Desktop/cfgen/com.Eltima.UpdaterAgent/...`，表明攻击者直接复用了 Eltima 更新框架代码。
* **关键 ObjC 类与原生 API 导入**：
  * ObjC 类表直接包含自建窗口类 `AuthorizationWindow`（未见系统 `_Authorization*` 符号导入，证实为自建伪授权界面）、`PTPusher*`、`PTBlockEventListener`、`RNEncryptor` 与 `RNDecryptor`。
  * 导入 `_OBJC_CLASS_$_NSTask`、`_OBJC_CLASS_$_NSWorkspace`、`_NSWorkspaceDidActivateApplicationNotification` 以及 `libsqlite3`（`_sqlite3_open`、`_sqlite3_bind_`、`_sqlite3_column_` 等 30 余个符号）。
* **内置明文路径、命令与归档附属脚本**：
  * 二进制内明确命中 `cd /tmp; curl -s -o /tmp/upd.zip %@`、Chrome/Safari/Firefox 凭据文件路径、Electrum/Bitcoin 钱包路径及 `<wallet id="%d">` XML 模板；归档内检出 `mozilla.sh`、`pyDes.py`、`cb.py` 与 `Handbrake.dmg`。
  * 静态边界说明：逐字弹窗文案、拿到密码后的 `sudo -S` 提权命令流、钥匙串转储及 `LaunchAgent` 具体配置未在已提取的 `Updater` 字节节选中直接出现，属于同归档附属成员及 `OSX.Proton` 家族动态行为分析结果。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为本地样本库单包逆向实证档案，关联专题：`[密码框诱导] Credential Phishing` / `OSX.Proton` 供应链假专杀与假更新窃密案）
* **真实下载样本**：
  * 核心载荷 SHA-256：`061f056338e00d38cdfb6b1f40d8e4f8d3f1d7214f6d9a48d0d91d766b7574b7`
  * 原始归档包 SHA-256：`73983011a961fcbdff5682986a3f871b6c1638fdc088edd21e368ba16912c7f5`（`Proton.zip`）
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.Proton_061f056338e0_Proton.zip`
  * 样本总库载荷路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.Proton_061f056338e00d38.bin`
  * 本地已解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\061f056338e00d38\inner_extracted\061f0563_Updater`
