# [sample] macOS OSX.Pwnet UPX 加壳假字体修复载荷与系统后台持久化实样

* **攻击类型**：高危权限诱导 · 假浏览器字体修复诱饵分发、原生管理员授权框借壳提权与 `LaunchDaemons` 僵尸后门持久化
* **活跃时间与地区**：Objective-See 公开恶意样本库收录归档 · 全球范围（macOS 桌面端） · 主载荷体积 `194,544` 字节（约 194 KB）
* **涉事软件与样本**：
  * **恶意家族**：`OSX.Pwnet`
  * **伪装载体与载荷命名**：归档包 `Pwnet.zip` / 诱饵包名 `fontfix.zip`、`inst.zip`；解包主载荷 `com.dynamsoft.WebHelper`（仿冒 Dynamsoft 合法浏览器 WebHelper 组件）
  * **签名与标识**：Ad-Hoc 临时签名，`signing_id = pwnednet-55554944bbc877aca97a30708ad264f0870ab277`（`adhoc = true`，无有效证书链与 Entitlements）
  * **历史关联诱饵链接**：`vlone[.]cc/fontfix.zip`、`vlone[.]cc/inst.zip`（家族档案记录，本样本静态Dump仅见 `hxxps://` 协议前缀）
  * **持久化路径**：`/Library/LaunchDaemons/`
  * **主载荷 SHA-256**：`9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3`
  * **归档包 SHA-256**：`1fb6faa3c2284e6e30aaa7ec0f3c87341196a64dbfca37905e7d7bb9a8ce4a73`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Pwnet_9a8792864ac0_Pwnet.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Pwnet_9a8792864ac08897.WebHelper`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页假「字体修复」诱饵投递与组件伪装

* **行为序列与强迫交互**：
  1. 攻击者借网页渲染异常或浏览器「缺失字体 / 字体损坏」诱饵（以及部分游戏外挂名义，如 CS:GO 辅助工具）分发假字体修复压缩包 `fontfix.zip` 或 `inst.zip`。
  2. 压缩包解出 `194,544` 字节的 `x86_64` Mach-O 可执行文件 `com.dynamsoft.WebHelper`，在文件名与组件名上直接仿冒合法的 Dynamsoft WebHelper 浏览器扩展组件，以降低用户对可执行文件的怀疑并诱导双击运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页弹窗谎称所需字体资源缺失或损坏，以「修复损坏字体 / 安装辅助工具」为借口诱导用户点击「Fix」下载并运行假字体修复包 `fontfix.zip`。

![阶段 1 实景（本机实拍 · 同行为序列参照）：伪造 Chrome 风格「Missing font」弹窗覆盖乱码网页，声称所需字体资源缺失或损坏，列出 Font resource 与 Repair 说明并诱导点击蓝色 Fix 按钮](../../../../assets/samples/macos/ref_lab_chrome_missing_font_lure.png)

#### 阶段 2：借系统原生管理员授权框完成提权

* **行为序列与强迫交互**：
  1. `com.dynamsoft.WebHelper` 无自绘窗口与品牌图标，运行后由 macOS 安装器或终端触发系统原生管理员授权框，弹窗进程标识显示高仿组件名，令用户误以为是在授权「修复字体」所需的系统变更。
  2. 与假冒窗口不同，此处弹出的授权框为 macOS 原生真框；一旦受害者输入管理员密码确认，恶意进程即合法获得 root 级执行能力（或进一步配合辅助功能控制权限实现跨窗操作与防撤权）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助系统原生管理员授权提示要求输入密码允许组件更改，使受害者误认为正在执行正常的字体资源修复或组件激活。

![阶段 2 实景（本机实拍 · 同行为序列参照）：macOS 原生管理员授权弹窗（图中以高仿 `com.apple.audio.driver2` 进程请求系统更改为例，提示输入密码以允许操作）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 延伸实景（本机实拍 · 同行为序列参照）：系统设置「Security & Privacy → Privacy → Accessibility」授权界面，展示伪装系统驱动名的进程获授控制电脑权限以维持操控与防撤权](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：`launchctl` 加载系统级守护进程实现持久驻留

* **行为序列与强迫交互**：
  1. 载荷通过静态导入的 `_system` 与 `_popen` 调用系统命令工具 `launchctl`，读取并执行内置指令 `"launchctl load -D system"` 与 `"launchctl unload /Library/LaunchDaemons/"`。
  2. 通过向 `/Library/LaunchDaemons/` 写入并加载系统级守护进程配置，恶意程序以 root 权限实现开机自启与后台常驻，普通用户难以察觉或撤销。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：环境探测、二阶段载荷拉取与僵尸网络接入

* **行为序列与强迫交互**：
  1. 程序调用 `_sysctl` 对宿主机运行环境进行探测。
  2. 随后通过静态链接的 `libcurl.4`（导入 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_cleanup`）发起外部网络请求下载二阶段载荷。
  3. 结合 `OSX.Pwnet` 家族已知行为链，该僵尸后门常驻后最终投放 `XMRig` 门罗币挖矿木马并将受害主机接入受控僵尸网络。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 文件头与加壳规避特征**：
  * 落盘实体 `com.dynamsoft.WebHelper` 大小为 `194,544` 字节，文件头魔数为 `cffaedfe07000001`，确认为 `x86_64` 架构 Mach-O 可执行文件，含 18 条 load commands。
  * 二进制经过 UPX 加壳处理，隐藏了主体业务逻辑与硬编码外联配置，阻碍直接静态反编译。
* **签名状态与 `CodeDirectory` 标识**：
  * `adhoc = true`（Ad-Hoc 临时签名），`signing_id = "pwnednet-55554944bbc877aca97a30708ad264f0870ab277"`，无 Apple 开发者证书链，无 Entitlements 权限声明。
* **符号表（`LC_SYMTAB`）与高价值字符串实证**：
  * `LC_SYMTAB` 共含 `1,028` 个符号，动态链接 `libcurl.4`。
  * 实测导入关键 API：`_curl_easy_init`、`_curl_easy_cleanup`、`_curl_easy_perform`、`_curl_easy_setopt`、`_popen`、`_system`、`_sysctl`。
  * 二进制高价值字符串实测检出：`"launchctl load -D system"`、`"launchctl unload /Library/LaunchDaemons/"`、`"Library/LaunchDaemons/"` 以及 `"hxxps://"` 协议前缀。
* **静态分析边界说明**：
  * UPX 加壳与符号隐藏导致具体 C2 域名与二阶段载荷 URL 未在静态串表中明文暴露（`vlone[.]cc/fontfix.zip`、`inst.zip` 及最终 `XMRig` 矿机投放属 `OSX.Pwnet` 家族历史归档与动态已知情报）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地归档恶意实样深度静态逆向分析档案，无独立外部网页报告。
* **真实下载样本**：
  * **主载荷 SHA-256**：`9a8792864ac08897d19423405ac8effc80e5b4fc55d14c5bdc0467c70f59b5a3`
  * **归档包 SHA-256**：`1fb6faa3c2284e6e30aaa7ec0f3c87341196a64dbfca37905e7d7bb9a8ce4a73`（来源池：`ObjectiveSee_Local`）
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Pwnet_9a8792864ac0_Pwnet.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Pwnet_9a8792864ac08897.WebHelper`
  * **本地解包与原始归档路径**：
    * [com.dynamsoft.WebHelper](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a8792864ac08897/com.dynamsoft.WebHelper)（`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a8792864ac08897\com.dynamsoft.WebHelper`）
    * [Pwnet.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Pwnet.zip)（`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Pwnet.zip`，解压密码 `infect3d`）
