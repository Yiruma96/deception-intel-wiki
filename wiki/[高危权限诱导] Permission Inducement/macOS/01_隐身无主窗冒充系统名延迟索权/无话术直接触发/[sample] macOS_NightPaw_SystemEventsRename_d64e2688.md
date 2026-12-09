# [sample] macOS_NightPaw_SystemEventsRename_d64e2688（NightPaw 后门调用 osascript 操控 System Events 篡改进程名并实施截屏窃密实样）

* **攻击类型**：高危权限诱导 · AppleEvents 自动化权限滥用（进程名动态伪装）与 macOS 屏幕录制（Screen Recording）越权采集
* **活跃时间与地区**：2025 年（Moonlock Lab 公开披露该家族情报）· 面向 macOS 桌面用户的定向后门载荷（单包体积 73,360 字节；具体受影响地区、感染数量与涉案金额未在原始样本档案中披露）
* **涉事软件与样本**：
  * 恶意家族与归档路径：`NightPaw`（Objective-See 样本库归档路径 `NightPaw/7bb9b3ea882db648578ea396a9a8cec5.bin`）
  * 签名与权限声明：Ad-Hoc 临时签名（`signing_id = nightpaw-55554944bc33838a92403baf8d0de86a77760c5e`，无有效 Apple 开发者证书链）；Entitlements 持留 `com.apple.security.get-task-allow`、`com.apple.security.cs.debugger`、`com.apple.security.cs.allow-unsigned-executable-memory`、`com.apple.security.cs.disable-executable-page-protection`、`com.apple.security.cs.allow-dyld-environment-variables`
  * 核心诱导与滥用接口：AppleEvents 自动化控制（`osascript` 操控 `System Events`）与系统屏幕录制（`screencapture`）
  * 样本哈希：主载荷 SHA-256 `d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a`；原始加密归档 ZIP SHA-256 `0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/NightPaw_d64e2688344c_NightPaw.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/NightPaw_d64e2688344c685c.bin`；本地解包留存路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d64e2688344c685c\7bb9b3ea882db648578ea396a9a8cec5.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无界面 Ad-Hoc 轻量载荷落盘与伪装启动

* **行为序列与强迫交互**：
  1. 攻击者投递名为 `NightPaw` 家族的 73,360 字节 x86_64 纯 C 实现 Mach-O 载荷（内部无 Objective-C 自绘界面类与方法，不通过自定义 GUI 窗口与用户交互，而是直接依托系统原生授权框推动权限获取）。
  2. 二进制携带 `nightpaw-` 前缀的 Ad-Hoc 临时签名，并在 Entitlements 中预设多项调试与未签名内存执行权限，以便在后续运行阶段隐藏自身行为或规避常规检测；具体前置社工投递方式未包含在载荷二进制内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术（该载荷无自绘 UI 文案，依赖后续系统原生授权弹窗）。

![阶段 1 实景（同行为序列伪装系统授权框参照 · Objective-See Coldroot 授权弹窗）：无自绘界面的系统马甲载荷常伪装成系统辅助进程或驱动组件请求授权](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 2：借 AppleEvents 触发自动化授权并动态篡改进程展示名

* **行为序列与强迫交互**：
  1. 载荷通过 `_popen` 与 `_system` 先执行 `ps -p %d >/dev/null 2>&1` 探测指定 PID 进程存活状态。
  2. 随后调用 `osascript -e 'tell application "System Events" to set name of (first process whose unix id is %d) to "%s"' 2>/dev/null`，向 `System Events` 发送 AppleEvents 控制指令；首次执行该动作时，macOS 会弹出系统原生的自动化控制（Automation）确认框，一旦用户点击「允许」，载荷即可将自身或目标进程的展示名动态改写为任意伪装名称以隐匿身份。
* **真实诱骗原话 / 界面文案**：

> **【系统原生 AppleEvents 自动化授权弹窗（macOS 系统模板参考）】**
> * 首次通过 `osascript` 操控 `System Events` 触发系统提示：`"<程序名> 想要控制 System Events"`（允许控制将授权该应用通过脚本向其他应用或系统事件发送指令），弹窗提供「不允许 / 允许」按钮。

#### 阶段 3：诱导开启永久「屏幕录制（Screen Recording）」权限

* **行为序列与强迫交互**：
  1. 在系统环境交互阶段，载荷内置命令行调用 `screencapture -x -t png -C %s 2>/dev/null`（`-x` 参数关闭快门提示音，`-C` 参数捕获鼠标光标），以全屏静默方式生成桌面 PNG 截图。
  2. 首次执行截屏命令会触发 macOS 屏幕录制（Screen Recording）TCC 授权提示；用户一旦在弹窗或「系统设置 → 隐私与安全性 → 屏幕录制」中勾选放行，该后台进程即可脱离单窗口选择器限制，持续静默截取完整桌面画面。
* **真实诱骗原话 / 界面文案**：

> **【系统原生屏幕录制授权弹窗及权限引导（同序列系统模板及实景参考）】**
> * 系统屏幕录制 TCC 弹窗：提示 `"<程序名> 想要录制此电脑的屏幕"`，提供「不允许 / 允许」按钮。
> * 权限引导面板参照（OBS Studio 同类多权限引导界面实景）：界面列出 `"Screen Recording"`（屏幕录制）、`"Camera"`、`"Microphone"`、`"Accessibility"`（辅助功能）并附带 `"Open Screen Recording Preferences"`（打开屏幕录制偏好设置）等一键跳转按钮。

![阶段 3 实景（同行为序列屏幕录制权限引导参照 · macOS Review App Permissions 界面）：诱导用户在隐私设置中授予「Screen Recording」与辅助功能权限以获得后台持续截屏能力](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 4：系统信息采集与截屏外传

* **行为序列与强迫交互**：
  1. 载荷导入表包含 `_collect_system_info` 与 `_generate_system_headers` 符号，用于采集宿主机系统指纹信息并构造请求头。
  2. 将 `screencapture` 生成的全屏 PNG 图像与采集到的系统信息打包回传（具体 C2 地址、目标进程改名字符串正文及持久化机制未在当前二进制明文中直接出现，需在动态沙箱中进一步捕获确认）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 结构与纯 C 轻量实现**：
  * 本地留存 `7bb9b3ea882db648578ea396a9a8cec5.bin` 实测 `73,360` 字节，SHA-256 为 `d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a`。
  * 文件头 magic 为 `cffaedfe07000001`（64 位 little-endian Mach-O `0xfeedfacf`，CPU 类型 `0x01000007` 即 `x86_64`，`ncmds=17`，`sym_count=87`）；`objc_classes` 与 `objc_methods` 均为空，证实为无 Objective-C 界面的纯 C 系统调用程序。
* **关键字符串与高危 API 实证**：
  * 进程存活探测与 `System Events` 更名命令：
    ```bash
    ps -p %d >/dev/null 2>&1 && ...
    osascript -e 'tell application "System Events" to set name of (first process whose unix id is %d) to "%s"' 2>/dev/null
    ```
  * 静默全屏截屏命令：
    ```bash
    screencapture -x -t png -C %s 2>/dev/null
    ```
  * 符号表关键导入与内部函数：`_popen`、`_system`、`_collect_system_info`、`_generate_system_headers`。
* **签名与调试类 Entitlements 特征**：
  * 深度元数据检出 Ad-Hoc 签名标识 `nightpaw-55554944bc33838a92403baf8d0de86a77760c5e`（无有效证书链），Entitlements 包含 `com.apple.security.cs.allow-unsigned-executable-memory`、`com.apple.security.cs.disable-executable-page-protection`、`com.apple.security.cs.allow-dyld-environment-variables`、`com.apple.security.get-task-allow` 与 `com.apple.security.cs.debugger`。
* **静态边界诚实说明**：
  * 静态二进制中未直接检出 `CGEventTap` 键盘事件钩子字符串，亦未明文包含 C2 服务器地址与具体的被改名目标进程字符串，外联细节需依赖动态运行观测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附独立外部网页报告链接（本篇依据 Objective-See 样本归档元数据、Moonlock Lab 2025 年 `NightPaw` 家族公开情报及本地实样静态逆向整理；关联同族事件为 `[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案`）。
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local`（归档内路径 `NightPaw/7bb9b3ea882db648578ea396a9a8cec5.bin`）
  * 完整 SHA-256（Mach-O 主载荷）：`d64e2688344c685c4156819156bdb15630d1168314b21c919eee5540b1beb54a`
  * 原始加密归档 ZIP SHA-256：`0014ef3edb8e23d9e1a6fd0386ee88f35a57c9b06830ed488c29b4c13d0c5013`
  * 本地 `样本总库_All_Samples` 路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/NightPaw_d64e2688344c_NightPaw.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/NightPaw_d64e2688344c685c.bin`
  * 本地辅助留存路径：
    * [7bb9b3ea882db648578ea396a9a8cec5.bin](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d64e2688344c685c/7bb9b3ea882db648578ea396a9a8cec5.bin)
    * [NightPaw.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/NightPaw.zip)
