# [sample] macOS_AMOS_2025Feb_FakeSaaSTaskTrackr_DMG_b0ce991e（2025-02-26 AMOS虚构办公协作软件TaskTrackr.dmg：636KB无公证DMG借求职面试/项目协作诱骗Mac员工运行窃密）

* **攻击类型**：密码框诱导 · 虚构冷门办公协作 SaaS 品牌的 macOS 恶意 DMG 与脚本自检窃密
* **活跃时间与地区**：2025-02-26（MalwareBazaar 首次捕获） · 面向远程办公人员、求职面试者与外包协作 Mac 用户群体 · 关联定量指标为单包 DMG 磁盘体积 `635,721` 字节（约 635.7 KB），zlib 解压后卷体积 `2,009,088` 字节，内含 `3` 个 Mach-O 切片
* **涉事软件与样本**：
  * **伪装应用与家族**：凭空虚构的办公任务协作软件 `TaskTrackr`（交付文件名 `TaskTrackr.dmg`，搭配仿制产品官网与招聘/外包测试话术，刻意避开头部知名软件白名单核验） · 所属恶意家族 `AMOS (AtomicStealer)` / `AMOS-FakeSaaS`
  * **代码签名与权限配置**：无开发者证书链（`certs=[]`）与明文 `Info.plist`（`plists=[]`）；Ad-Hoc 临时自签 `signing_id` 为 `project-5555494458797209f96a3c9289a97e2b78a73955`，entitlements 仅含 `com.apple.application-identifier`
  * **样本哈希**：SHA-256 `b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e` · 原始加密归档 SHA-256 `4c5db965e88f4fc1b4fb772936020dfe73ca52786b51756caedb05f5a80efcb5`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-FakeSaaS_b0ce991e5088_b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-FakeSaaS_b0ce991e5088e585.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（虚构冷门 SaaS 品牌与求职协作诱饵）

* **行为序列与强迫交互**：
  1. 攻击者不再仿冒知名大厂软件，而是凭空虚构一款名为 `TaskTrackr` 的办公任务协作应用，并配合仿制官网与远程求职面试、外包项目协作测试等社交话术投递给目标 Mac 员工。
  2. 受害者被诱导下载体积为 `635,721` 字节（约 635.7 KB）的无公证磁盘映像 `TaskTrackr.dmg`，因品牌全新冷门而绕过依赖知名软件库校验的常规认知防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导挂载、终端拖放与绕过 Gatekeeper 启动

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `TaskTrackr.dmg` 后，Finder 安装窗口展示自定义背景图（`has_bg_image=true`），顶部以方括号标注「SETUP」，下方灰色区域带有右向引导箭头。
  2. 界面文字要求用户打开终端（`Terminal.app`）并将应用拖放安装，以此诱导用户主动绕过 macOS Gatekeeper 对未公证程序的拦截。
* **真实诱骗原话 / 界面文案**：

> **【DMG 安装窗口界面文案】**
> * `"[ SETUP ]"`（`[ 安装设置 ]`）
> * `"OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP"`（`打开终端，拖放以安装该应用`）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 `b0ce991e5088`）：白色 DMG 背景顶部显示 [ SETUP ] 标题，文字提示 OPEN TERMINAL, DRAG AND DROP TO INSTALL THE APP，下方带右箭头拖放区域](../../../../assets/samples/macos/b0ce991e5088_dmg_background.png)

#### 阶段 3：挂载卷名校验、反分析探测与假系统密码框索密

* **行为序列与强迫交互**：
  1. 载荷启动后，内嵌 Base64 脚本解码执行 `osascript` 的 `list disks` 命令枚举当前已挂载磁盘卷，校验卷名中是否包含 `"TaskTrackr"`（若未处于预期挂载点则静默退出，以规避安全沙箱分析）；同时内层 Mach-O 导入 `_ptrace`（反调试）与 `_sysctl`（环境探测）对抗动态分析。
  2. （静态边界与同族行为说明）本地解包提取的 Base64 脚本在卷校验段后截断，明文 URL 与假弹窗逐字文案未直接在静态字节中显现；按 AMOS-FakeSaaS 同族动态行为链路，程序在展示虚构任务看板后借“同步团队任务需要访问钥匙串”为名弹出高仿 macOS `SecurityAgent` 系统密码框，初期保留 `Cancel / OK` 按钮，点击取消或输错后切换为递进报错重弹状态，索要企业 Mac 登录口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原归档记录（基于 AMOS-FakeSaaS 同族动态参考，本单包 Base64 脚本在挂载卷校验段后截断，逐字文本未在静态字节中直接展开）：首屏展示「你已被加入 Q1 增长项目，查看任务看板」，点击「开始协作」后依次弹出「TaskTrackr 需要访问您的钥匙串以同步团队任务」及「请输入 Mac 登录密码以继续」，附带蓝色「继续」与灰色「稍后」按钮，输错后继续重弹收集。

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁写“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：经本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：窃密、打包与外传收割

* **行为序列与强迫交互**：
  1. 按 AMOS 同族动态链路，载荷取得真实开机密码后，提取受害者本机 `login.keychain` 钥匙串、浏览器 Cookie 与企业登录凭据、Telegram 会话以及加密钱包文件。
  2. 数据打包压缩后经 HTTP POST 外传至控制端（本样本静态 URL 与行为命中串仅含通用系统/plist 键名，C2 端点需在运行期解密）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器结构与卷自检脚本**：实样磁盘体积 `635,721` 字节，文件头 magic `78da`（zlib 压缩流），解压后卷体积 `2,009,088` 字节，`dmg.has_bg_image=true`，`dmg.plists=[]`、`certs=[]`、`urls=[]`。提取到的 Base64 脚本解码前缀如下（其余串仅为 `http://www.apple.com/DTDs/PropertyList-1.0.dtd`、`Terminal.app` 与 `base64 --decode` 等通用字符串）：
  ```bash
  #!/bin/bash
  osascript -e 'on run ... set volumeList to list disks ... if vol contains "TaskTrackr" then set setupVolume to vol'
  ```
* **Mach-O 反调试与环境探测符号**：内含 `3` 个 Mach-O 切片（`18` 条 load commands、`45` 个符号，无 ObjC 方法），导入符号表包含 `_ptrace`（反调试）、`_sysctl`（环境探测）、`_system`（shell 命令执行）与 `__ZNSt3__120__throw_system_errorEiPKc`；Ad-Hoc 临时自签 `signing_id` 为 `project-5555494458797209f96a3c9289a97e2b78a73955`，entitlements 仅含 `com.apple.application-identifier`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（捕获日期 `2025-02-26`，情报标签 `AmosStealer, dmg`）
  * 完整 SHA-256：`b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e`（原始归档包 SHA-256：`4c5db965e88f4fc1b4fb772936020dfe73ca52786b51756caedb05f5a80efcb5`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-FakeSaaS_b0ce991e5088_b0ce991e5088e585259652a000281d0abd79120a67d079f0763c18ef9665162e.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-FakeSaaS_b0ce991e5088e585.dmg`
