# [sample] macOS_AMOS_2024Dec_KoreanKakaoTalk_141KBDMG_ffe7215f（2024-12-18 AMOS仿韩国国民通讯软件KakaoTalk_v.7.40.dmg：141KB极简无公证DMG定向东亚Mac用户窃密）

* **攻击类型**：密码框诱导 · 仿冒东亚通讯软件的 macOS 恶意 DMG 载荷与脚本化假系统密码框窃密
* **活跃时间与地区**：2024-12-18（MalwareBazaar 首次捕获） · 定向韩国及东亚地区高活跃度 Mac 桌面用户群体 · 关联定量指标为单包 DMG 磁盘体积 `140,960` 字节（约 141.0 KB），zlib 解压后卷体积 `1,484,800` 字节，内含 `3` 个 Mach-O 切片
* **涉事软件与样本**：
  * **伪装应用与家族**：仿冒韩国国民级通讯软件 `KakaoTalk`（交付文件名 `KakaoTalk_v.7.40.dmg`，正版厂商 `Kakao Corp.` 客户端体积通常逾 50 MB） · 所属恶意家族 `AMOS (AtomicStealer)` / `AMOS-KakaoTalk`
  * **代码签名与权限配置**：DMG 无开发者证书与公证元数据（`plists=[]`、`certs=[]`）；内层 `3` 个 Mach-O 切片（`x86_64`×2、`arm64`）均为 Ad-Hoc 临时自签，`signing_id` 为 `target-55554944341d1f447f303bb7a18eb46e8bf6a9e5`，仅声明 `com.apple.application-identifier` entitlement
  * **样本哈希**：SHA-256 `ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9` · 原始加密归档 SHA-256 `ea9f876d2e033a4f4a293c612f51d2b6ef098a0c855b702b96b03a68f2705039`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-KakaoTalk_ffe7215f535e_ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-KakaoTalk_ffe7215f535e5be2.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（东亚头部通讯客户端仿冒分发）

* **行为序列与强迫交互**：
  1. 攻击者瞄准韩国及东亚加密货币高活跃度 Mac 群体，通过非官方下载导流渠道分发冒充韩国国民级通讯软件桌面更新包的 `KakaoTalk_v.7.40.dmg`。
  2. 尽管正版 KakaoTalk 客户端体积逾 50 MB，该恶意磁盘映像却被极度压缩为仅 `140,960` 字节（约 141.0 KB）的极简无公证 DMG，借用户对日常通讯软件更新的信任诱使其下载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载、终端拖放与绕过 Gatekeeper 启动

* **行为序列与强迫交互**：
  1. 受害者下载并双击挂载 `KakaoTalk_v.7.40.dmg` 后，Finder 安装窗口加载自定义背景图（`has_bg_image=true`），呈现极简白底「SETUP」引导面板。
  2. 界面文字与灰色投放区右箭头引导受害者打开系统终端（`Terminal.app`）并将应用拖放安装，或通过右键「打开」方式手动绕过 macOS Gatekeeper 对未公证程序的双击拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装窗口界面文案】**
> * `"[ SETUP ]"`（`[ 安装设置 ]`）
> * `"OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP"`（`打开终端，拖放以安装该应用`）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 `ffe7215f535e`）：白色 DMG 背景顶部显示方括号装饰的 SETUP 标题，下方提示 OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP，灰色投放区中央含黑色右箭头引导用户拖放运行](../../../../assets/samples/macos/ffe7215f535e_dmg_background.png)

#### 阶段 3：挂载卷自检与脚本驱动假系统密码框循环索密

* **行为序列与强迫交互**：
  1. 启动后，DMG 内嵌的 Base64 编码脚本通过 `bash -c "$(echo "$funcname" | base64 -D)"` 解码执行，先调用 `osascript` 枚举当前已挂载磁盘卷（`list disks`），检查卷名是否包含 `"KakaoTalk"`，定位安装卷后再拉起内层仅导入 `_system` 的最小跳板 Mach-O。
  2. （静态边界与同族行为说明）本地解包获取的 Base64 脚本在卷校验段之后发生截断，且内层 Mach-O 未包含明文弹窗字符串；按 AMOS 家族既定动态行为链路，载荷在 `Terminal.app` 与 `osascript` 桥接下弹出高仿 macOS `SecurityAgent` 系统认证框，初期刻意保留 `Cancel / OK` 双按钮以降低戒心，但点击取消会被循环拦截重弹，留空或输入错误密码则会切换为 `Incorrect password. Please try again.` 递进报错重试态，迫使用户输入真实开机口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（基于 AMOS 同族动态参考，本单包 Base64 脚本在挂载卷校验段后截断，逐字弹窗文本未在静态字节中直接展开）：载荷借 `osascript` 拉起仿 macOS 系统密码框，以「KakaoTalk 更新 / macOS 需要输入登录密码以完成安装」为由索取本机登录密码，并在取消或验密失败时循环重弹。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁写“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：经本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃密、打包与外传收割

* **行为序列与强迫交互**：
  1. 按 AMOS 家族既定动态行为链路，在获取真实系统管理员密码后，窃密模块立即遍历 macOS 钥匙串（Keychain）、主流浏览器 Cookie 与保存凭据、加密货币钱包以及桌面敏感文档。
  2. 收集的敏感数据经压缩打包后通过 HTTP POST 外传至攻击者控制端（本样本静态解包内层 Mach-O 仅 24 个符号且无明文 C2 地址，外传端点需在动态执行期进一步提取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器结构与压缩特征**：磁盘实样体积精确为 `140,960` 字节，文件头 magic `78da` 指向 zlib 压缩流；解包后卷体积 `1,484,800` 字节，设置 `dmg.has_bg_image=true`，镜像内无 `plists` 与证书链（`certs=[]`）。
* **Base64 包装的卷校验脚本与终端桥接特征**：静态命中 `bash -c "$(echo "$funcname" | base64 -D)"`、`Terminal.app`、`file:///System/Applications/Utilities/Terminal.app/` 与 `com.apple.Terminal` 等字符串；内嵌 Base64 脚本解码前缀如下（其余 URL 仅为 Apple PropertyList DTD 样板 `http://www.apple.com/DTDs/PropertyList-1.0.dtd`，非 C2 地址）：
  ```bash
  #!/bin/bash
  osascript -e 'on run … set volumeList to list disks … repeat with vol in volumeList … if vol contains "KakaoTalk" then set setupVolume to vol…'
  ```
* **内层 Mach-O 符号与 Ad-Hoc 签名特征**：镜像内含 `3` 个 Mach-O 切片（`x86_64`×2、`arm64`），每切片含 `18` 条 load commands、`24` 个符号，无 Objective-C 类与方法，导入表仅包含 `_system`（典型的最小 shell 跳板式加载器）；三切片均使用 Ad-Hoc 临时自签，`signing_id` 为 `target-55554944341d1f447f303bb7a18eb46e8bf6a9e5`，entitlements 仅含 `com.apple.application-identifier`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2024-12-18`，情报标签 `AmosStealer, dmg`）
  * 完整 SHA-256：`ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9`（原始归档包 SHA-256：`ea9f876d2e033a4f4a293c612f51d2b6ef098a0c855b702b96b03a68f2705039`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-KakaoTalk_ffe7215f535e_ffe7215f535e5be266eb4ae1b56cd2da8d81e6ce76d372651a3c7dccacdff7b9.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-KakaoTalk_ffe7215f535e5be2.dmg`
