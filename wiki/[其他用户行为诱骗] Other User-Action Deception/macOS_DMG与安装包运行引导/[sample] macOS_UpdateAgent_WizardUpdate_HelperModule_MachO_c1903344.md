# [sample] macOS_UpdateAgent_WizardUpdate_HelperModule_MachO_c1903344（UpdateAgent / WizardUpdate 家族隐匿无签名持久化投放模块 HelperModule 实样）

* **攻击类型**：高危权限诱导与系统马甲潜伏 · 假冒系统更新/浏览器插件诱导下载 + ZIP 嵌套裸二进制 `HelperModule` 静默投放与分阶段加载
* **活跃时间与地区**：2021 年 10 月 22 日首次捕获（来源 MalwareBazaar） · 面向 macOS 桌面端用户（具体地区与感染量未披露） · 外层 ZIP 体积 `13,829` 字节，内层 `HelperModule` Mach-O 体积 `90,768` 字节
* **涉事软件与样本**：
  * **伪装组件名**：`HelperModule`（内层裸二进制名，无外层 `.app` 包外壳；家族常以 `UpdateAgent`、`WizardUpdate` 假冒更新代理）
  * **恶意家族**：`UpdateAgent/WizardUpdate`
  * **签名状态**：完全无代码签名（`signed=false`、`adhoc=false`、`signing_id=""`、`certs=[]`、`entitlements=[]`）
  * **关键 API 能力**：静态导入表唯一执行符号为 `_popen`（收敛至 `popen -> /bin/sh` 管道执行）
  * **样本 SHA-256（外层 ZIP）**：`c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5`
  * **归档元数据记录哈希**：`3ec6b832b8942b877d370b219489e95280923c1ce0dd1f0aa78e4d73ecad2f9f`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/UpdateAgent_WizardUpdate_c19033444f29_c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/UpdateAgent_WizardUpdate_c19033444f29cb39.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假更新下载页投递与 ZIP 嵌套单二进制封装

* **行为序列与强迫交互**：
  1. 同家族攻击链通常借助伪造的浏览器组件、Adobe Flash Player 或系统更新提示页面，诱导用户下载安装更新包（`UpdateAgent` / `WizardUpdate`）。
  2. 本实样落盘形态为 `13,829` 字节的 ZIP 容器，内仅嵌套单个名为 `HelperModule` 的无外壳裸 `x86_64` Mach-O 可执行文件（`90,768` 字节，无 DMG 或 PKG 外壳）。
* **真实诱骗原话 / 界面文案**：

> **【同家族常见诱骗界面文案（非本单包二进制内直出）】**
> * 「Adobe Flash Player 已过期，请更新以继续」
> * 「macOS 有可用更新，立即安装」

![阶段 1 实景（同序列参考图）：浏览器在异常网页上弹出伪造「System font required」组件升级弹窗，以文字渲染异常相要挟并突出 Download font 按钮](../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：中性系统组件命名掩护与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 内层可执行体仅以中性系统组件名称 `HelperModule` 命名，无 `.app` 目录结构与 `Info.plist` 标识，落地至用户目录后极易与合法软件的 Helper 组件混淆。
  2. 因二进制完全无签名，macOS 首次直接运行会触发 Gatekeeper 拦截；同家族分发流程通过页面引导用户「右键 → 打开 → 仍要打开」完成人工放行，并在后续同家族变体中利用 shell 剥离 `com.apple.quarantine` 隔离属性、或借伪安装弹窗索取系统变更授权。
* **真实诱骗原话 / 界面文案**：

> **【同家族常见绕过与授权引导话术（非本单包二进制内直出）】**
> * 引导用户按「右键 → 打开 → 仍要打开」绕过系统提示；部分同家族变体在伪安装窗口以「需要验证以安装更新」索取管理员密码。

![阶段 2 实景（同序列系统授权弹窗参照）：macOS 系统授权弹窗显示伪装系统组件「com.apple.audio.driver2 wants to make changes. Enter your password to allow this.」](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：隐身无窗潜伏、Shell 管道调用与权限扩权参照

* **行为序列与强迫交互**：
  1. 本实样二进制内部不含 ObjC 视图类或界面字符串，落地执行时不弹出自有窗口，全程静默潜伏。
  2. 静态导入表实测唯一 API 为 `_popen`，将所有命令执行入口收敛到 `popen -> /bin/sh` 管道（同家族经由该管道调用 `curl`、`chmod +x`、`xattr`、`launchctl`、`plutil`/`defaults` 等系统工具）；若同序列攻击链进一步索取电脑控制权，则在系统辅助功能面板中诱导或级联勾选权限（下方附图为同序列辅助功能界面参照）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本二进制无明文 UI 字符串）。

![阶段 3 实景（同序列辅助功能界面参照）：macOS Security & Privacy → Privacy → Accessibility 列表中伪装系统服务获得控制电脑权限](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：LaunchAgents 持久化与二阶段载荷拉取

* **行为序列与强迫交互**：
  1. 同家族载荷通常将自身复制至 `~/Library/Application Support/` 并写入 `~/Library/LaunchAgents/*.plist`（设置 `RunAtLoad`/`KeepAlive`）建立登录自启与延迟拉起机制。
  2. 驻留后采集主机硬件与浏览器指纹回传云端，并按需拉取下游广告劫持或窃密二阶段载荷（如 `Bundlore` 等）；本实样因静态字符串加密或剥离，未在二进制中直接暴露明文 C2 URL 与驻留路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层体积与容器结构**：
  * 外层文件 `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` 为 `13,829` 字节 ZIP 压缩容器（魔数 `504b030414000800`），内部仅包含单一成员 `HelperModule`。
  * 成员 `HelperModule` 体积 `90,768` 字节，魔数 `cffaedfe07000001`，为标准 64 位 `x86_64` C++ Mach-O 可执行体。
* **Mach-O 静态解剖锚点**：
  * 链接运行库 `/usr/lib/libc++.1.dylib` 与 `/usr/lib/dyld`，包含 `__gcc_except_tab` 与 `__unwind_info` 异常展开段。
  * 包含 `17` 个 load command、`261` 个符号，唯一导入 API 符号为 `_popen`（无 `NSTask`、`posix_spawn`、`system` 等其它命令执行 API）。
  * 代码签名字段：`signed=false`、`adhoc=false`、`signing_id=""`、`certs=[]`、`entitlements=[]`。
* **静态提取边界**：该 Mach-O 的 `objc_classes`、`objc_methods`、`high_value_strings`、`urls` 与明文行为命中均为空，界面文案、C2 地址及具体 `LaunchAgents` 写入路径无法从静态明文直读，同家族行为链需结合动态执行观测确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本档案基于 MalwareBazaar 本地捕获实样静态逆向及同家族研究梳理）。
* **真实下载样本**：
  * **样本来源池**：`local_malwarebazaar_mac`（首次捕获日期：`2021-10-22`）
  * **外层 ZIP SHA-256**：`c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5`（归档元数据记录哈希：`3ec6b832b8942b877d370b219489e95280923c1ce0dd1f0aa78e4d73ecad2f9f`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/UpdateAgent_WizardUpdate_c19033444f29_c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/UpdateAgent_WizardUpdate_c19033444f29cb39.bin`
    * 辅助解包留存：`corpus/samples/unpacked/c19033444f29cb39/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5`
