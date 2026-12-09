# [事件] Cisco Talos披露macOS版微软Office与Teams等8项库注入权限窃取缺陷：劫持已授TCC正版应用免弹窗盗用摄像头、麦克风与录屏案

* **攻击类型**：macOS 权限寄生与动态库注入（Library Injection / Dylib Hijacking）· 借助允许加载未签名库的签名授权（`com.apple.security.cs.disable-library-validation`）劫持已获授 TCC 隐私权限的正版应用免弹窗继承权限
* **活跃时间与地区**：2024 年 3 月采样分析（Codesign 时间戳为 2024 年 3 月 20 日至 30 日），2024 年 8 月 19 日 Cisco Talos 公开披露 · 全球企业与个人 macOS 办公终端（共披露 8 项漏洞：微软已通过移除相关授权修复其中 4 项，认为属低风险并拒绝修复其余 4 项）
* **涉事软件与样本**：
  * **涉事应用、开发者 TeamID 与 CVE 编号清单**（TeamIdentifier 均为 `UBF8T346G9`）：
    1. **Microsoft Outlook**（`com.microsoft.Outlook`）— `TALOS-2024-1972` / `CVE-2024-42220`（仍受影响）
    2. **Microsoft Teams (work or school)** 主应用（`com.microsoft.teams2`）— `TALOS-2024-1973` / `CVE-2024-42004`（微软已更新移除 `disable-library-validation`）
    3. **Microsoft PowerPoint**（未披露修复）— `TALOS-2024-1974` / `CVE-2024-39804`（仍受影响）
    4. **Microsoft OneNote** — `TALOS-2024-1975` / `CVE-2024-41159`（微软已更新移除 `disable-library-validation`）
    5. **Microsoft Excel** — `TALOS-2024-1976` / `CVE-2024-43106`（仍受影响）
    6. **Microsoft Word** — `TALOS-2024-1977` / `CVE-2024-41165`（仍受影响）
    7. **Microsoft Teams (work or school) WebView.app** 辅助应用（`com.microsoft.teams2.helper`）— `TALOS-2024-1990` / `CVE-2024-41145`（微软已更新移除 `disable-library-validation`）
    8. **Microsoft Teams (work or school) com.microsoft.teams2.modulehost.app**（新版更名为 `Microsoft Teams ModuleHost.app`）— `TALOS-2024-1991` / `CVE-2024-41138`（微软已更新移除 `disable-library-validation`）
  * **关键高危权限与授权（Entitlements）**：`com.apple.security.cs.disable-library-validation`、`com.apple.security.app-sandbox`、`com.apple.security.device.camera`、`com.apple.security.device.microphone`、`com.apple.security.device.audio-input`、`com.apple.security.automation.apple-events`、`com.apple.security.temporary-exception.apple-events`、`com.apple.security.personal-information.addressbook`、`com.apple.security.personal-information.location`、`com.apple.security.files.downloads.read-write`、`com.apple.security.files.user-selected.read-write`、`keychain-access-groups`（`UBF8T346G9.com.microsoft.identity.universalstorage`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：受害者在日常办公中预先向正版应用授予 TCC 高危权限

* **行为序列与强迫交互**：
  1. 在 macOS 的分层隐私安全模型中，应用程序必须在签名授权（Entitlements）中声明对应能力（如 `com.apple.security.device.camera`），并在首次调用敏感资源时向用户弹出 TCC（Transparency, Consent, and Control）系统授权确认框。
  2. 受害者在日常安装与使用 Microsoft Teams、Outlook、Word、PowerPoint、OneNote 等正版办公软件期间，出于正常会议与办公需要，早已在系统 TCC 弹窗或“系统设置 → 隐私与安全性（Privacy & Security）”中为其批准了摄像头、麦克风、屏幕录制、文件夹访问及自动化事件等权限。
  3. 这些显式批准记录被持久化写入系统 TCC 数据库；此后正版应用再访问对应敏感硬件与数据时，系统不再重复弹窗确认。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统 TCC 隐私授权弹窗与设置面板（实验演示文案）】**
> * 演示应用弹窗示例：`"Malevolent App would like to access the camera."`（“Malevolent App”想要访问摄像头。）
> * 系统设置列表文案：`"Allow the applications below to access your camera."`（允许以下应用程序访问您的摄像头。）

![阶段 1 实景（报告原图）：macOS 系统设置“Privacy & Security → Camera”中展示已获授摄像头 TCC 权限的应用开关列表](../assets/report_screenshots/p1_perm/blog-talosintelligence-c-1fd40cc467_31ab5c46.png)

#### 阶段 2：攻击者落地无权限初始载荷并规避正面弹窗诱骗

* **行为序列与强迫交互**：
  1. 若恶意软件直接向用户请求摄像头、麦克风或屏幕录制等敏感权限，系统必然弹出 TCC 提示框且要求应用具备对应签名授权，极易引起用户警觉或被拒绝。
  2. 攻击者改为在终端落地低权限（本身不具备、也未申请高危 TCC 权限）的恶意代码或载荷，规避直接向系统或用户发起正面授权请求。
  3. 针对位于 `/Applications` 且已运行过的目标应用，若直接修改主目录文件会受到特定授权限制，但攻击者可将易受攻击的微软正版应用整体复制并修改至可写目录（例如 `/tmp`）中重新拉起执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用禁用库验证与相对路径加载向微软进程注入恶意 dylib

* **行为序列与强迫交互**：
  1. 尽管涉事 8 款 Microsoft 应用均启用了强化运行时（Hardened Runtime，代码中可见 `flags=0x10000(runtime)`）与应用沙箱（`com.apple.security.app-sandbox`），但微软为兼容插件将 `com.apple.security.cs.disable-library-validation` 设为 `true`，导致系统默认阻止加载未签名/非开发者签名第三方动态库的防线失效。
  2. 对于依赖相对路径 `@rpath`（如 `LC_RPATH` 指向 `@loader_path/../Frameworks`）导入动态库的 Outlook、Word、Excel、PowerPoint、OneNote 及 Teams 主应用 / `modulehost.app`，攻击者可替换或植入伪造的相对导入 `.dylib` 实现库劫持。
  3. 对于静态依赖表中看似未直接使用相对导入的辅助进程 `Microsoft Teams WebView.app`，其主函数 `_main` 在运行时通过 `__NSGetExecutablePath` 拼接相对路径 `../Frameworks/Microsoft Edge Framework.framework/.../Microsoft Edge Framework` 并调用 `dlopen` 动态加载，同样可被攻击者以恶意库替换并劫持 `ChromeMain` 执行流。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段在进程加载阶段静默触发，无用户交互界面）。

#### 阶段 4：以合法应用为代理免弹窗继承全部 TCC 权限与凭证访问

* **行为序列与强迫交互**：
  1. 由于 macOS TCC 机制高度信任已授权应用对其自身权限的“自我约束（self-police）”，一旦恶意动态库被注入目标微软应用进程空间，该恶意代码即以正版应用本身的名义运行。
  2. 借助这一“权限代理（permission broker）”效应，攻击者在**完全不触发任何新增 TCC 弹窗与用户交互**的前提下，直接继承目标应用全部已授 TCC 权限与 Entitlements：
     * 利用 Teams 等已获授会议权限的应用静默录制音频、拍摄照片或录制视频；
     * 利用除 Excel 外其余具备音频输入能力的应用进行录音，部分应用还可访问摄像头；
     * 利用除 Outlook 外其余受影响的 Office 应用向 Microsoft Outlook 发送 Apple Event（`com.apple.security.automation.apple-events` 及临时例外授权），实现**无用户提示暗中以受害者身份发送邮件**；
     * 借助任意受影响微软应用共有的 `keychain-access-groups`（`UBF8T346G9.com.microsoft.identity.universalstorage`）提取微软统一身份存储钥匙串条目。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默滥用已授权应用代理执行）。

---

### 真实样本静态逆向与代码对抗特征

* **1. 强化运行时下禁用库验证的高危 Entitlements（以 Microsoft Teams 与 Outlook 为例）**：
  * `codesign -dv --entitlements - "/Applications/Microsoft Teams (work or school).app"` 显示其同时带有沙箱、Hardened Runtime（`flags=0x10000(runtime)`）、摄像头/麦克风权限与禁用库验证配置：

```xml
Executable=/Applications/Microsoft Teams (work or school).app/Contents/MacOS/MSTeams
Identifier=com.microsoft.teams2
CodeDirectory v=20500 size=164256 flags=0x10000(runtime) hashes=5122+7 location=embedded
TeamIdentifier=UBF8T346G9

[Key] com.apple.security.app-sandbox
[Value] [Bool] true
[Key] com.apple.security.cs.allow-unsigned-executable-memory
[Value] [Bool] true
[Key] com.apple.security.cs.disable-library-validation
[Value] [Bool] true
[Key] com.apple.security.device.audio-input
[Value] [Bool] true
[Key] com.apple.security.device.camera
[Value] [Bool] true
[Key] com.apple.security.device.microphone
[Value] [Bool] true
[Key] keychain-access-groups
[Value] [Array]
  [String] UBF8T346G9.com.microsoft.identity.universalstorage
```

  * Microsoft Outlook（`com.microsoft.Outlook`）另携带 `com.apple.security.automation.apple-events`、`com.apple.security.personal-information.addressbook`、`com.apple.security.personal-information.location` 以及面向 `com.microsoft.word` / `com.microsoft.excel` / `com.microsoft.powerpoint` 等跨应用 Apple Events 临时例外列表和 `/Documents/Microsoft User Data/` 等多语言路径只读例外。
  * Teams 辅助进程 `com.microsoft.teams2.modulehost.app` 与 `Microsoft Teams WebView.app`（`com.microsoft.teams2.helper`）虽仅显式声明 3 个核心授权（`com.apple.security.cs.allow-jit`、`com.apple.security.cs.disable-library-validation`、`com.apple.security.personal-information.location`），仍可借主应用关系获取录音等能力。

* **2. 相对路径 `@rpath` 与 `LC_RPATH` 导入机制（以 Microsoft Outlook 为例）**：

```text
$ otool -L "/Applications/Microsoft Outlook.app/Contents/MacOS/Microsoft Outlook"
/Applications/Microsoft Outlook.app/Contents/MacOS/Microsoft Outlook:
        @rpath/OPF.framework/Resources/OPF_Common.dylib (compatibility version 1.0.0, current version 1.0.0)
        @rpath/ADAL4.framework/Versions/A/ADAL4 (compatibility version 0.0.0, current version 0.0.0)
        ...
$ otool -l "/Applications/Microsoft Outlook.app/Contents/MacOS/Microsoft Outlook" | grep LC_RPATH -A2
          cmd LC_RPATH
      cmdsize 40
         path @loader_path/../Frameworks (offset 12)
```

* **3. 无静态 `@rpath` 依赖辅助进程的运行时 `dlopen` 相对路径加载缺陷（`Microsoft Teams WebView.app`）**：
  * `otool -L` 仅显示 `/usr/lib/libSystem.B.dylib`，但在反编译 `_main` 中存在基于 `__NSGetExecutablePath` 拼接相对路径并直接 `dlopen` 加载 `Microsoft Edge Framework` 后调用 `ChromeMain` 的逻辑，从而在绕过静态依赖检查的同时暴露相同的动态库注入面：

```c
void _main(int32_t arg1, int64_t arg2)
{
    [...]
    uint64_t path_length = 0;
    [...]
    if (__NSGetExecutablePath(new_ptr, &path_length) == 0)
    {
        int64_t likely_executable_path = _dirname(new_ptr);
        [...]
        int64_t executable_path_length = (_strlen(likely_executable_path) + 0x63);
        int64_t edge_framework_path = wrapper_simil_malloc(executable_path_length);
        _snprintf(edge_framework_path, executable_path_length, "%s/%s", likely_executable_path, "../Frameworks/Microsoft Edge Framework.framework/Versions/122.0.2365.103/Microsoft Edge Framework");
        int64_t edge_framework_handler = _dlopen(edge_framework_path, 0x105);
        if (edge_framework_handler != 0)
        {
            int64_t ChromeMain_func = _dlsym(edge_framework_handler, "ChromeMain");
            [...]
            _exit(ChromeMain_func(((uint64_t)arg1), arg2));
        }
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How 8 Vulnerabilities in Microsoft Apps for macOS Pave the Way to Stealing TCC Permissions (Camera, Mic, Screen Recording) - Cisco Talos](https://blog.talosintelligence.com/how-multiple-vulnerabilities-in-microsoft-apps-for-macos-pave-the-way-to-stealing-permissions)
