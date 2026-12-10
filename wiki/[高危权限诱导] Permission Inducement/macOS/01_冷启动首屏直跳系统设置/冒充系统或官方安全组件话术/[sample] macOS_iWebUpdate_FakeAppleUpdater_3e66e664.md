# [sample] macOS iWebUpdate 仿冒苹果更新器诱导授权与 LaunchAgents 持久化样本剖析（3e66e664）

* **攻击类型**：高危权限诱导 · 仿冒系统/官方更新组件（macOS 无签名 Mach-O 假更新器、LaunchAgents 持久化与仿官方云端回连）
* **活跃时间与地区**：具体在野活跃时间与地区未披露 · 归档自 Objective-See macOS 恶意样本数据集
* **涉事软件与样本**：伪装组件名称 `iWebUpdate`（仿冒 Apple iWeb 更新组件） · 恶意家族 `OSX.iWebUpdate` · 签名状态：无签名（`code_sig.signed=false`，`id=N/A`，证书列表为空） · C2 端点：`hxxps://iwebservicescloud[.]com/api/v0` · 持久化路径：`Library/LaunchAgents/iwebupdate[.]plist` · 主载荷 SHA-256：`3e66e664b05b695b0b018d3539412e6643d036c6d1000e03b399986252bddbfb`（64 位 x86_64 Mach-O，161,624 字节） · 归档包 `iWebUpdate.zip` SHA-256：`91959fe6b5a5d0f687982177beff50a66f8dca9bd0b3eb3d93946a90f7ab7d49` · 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.iWebUpdate_3e66e664b05b_iWebUpdate.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.iWebUpdate_3e66e664b05b695b.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒品牌投递与系统更新伪装

* **行为序列与强迫交互**：
  1. 攻击者投递名为 `iWebUpdate` 的 64 位 x86_64 Mach-O 可执行文件（体积 161,624 字节），命名直接贴近 Apple 原生应用组件（iWeb 更新器）。
  2. 该可执行文件未携带任何 Apple 官方或第三方开发者代码签名证书（`signed=false`、`certs=[]`），但外部配置近似苹果云服务的仿冒域名 `iwebservicescloud[.]com`，借此向受害者营造“系统官方组件更新”的信任假象并诱导运行。
* **真实诱骗原话 / 界面文案**：原文及本地静态样本明文中未披露具体的安装或更新提示弹窗逐字文案，仅确认其通过 `iWebUpdate` 组件名与仿官方域名实施品牌伪装。

#### 阶段 2：系统管理员授权与辅助功能控制权诱导（同序列机制参照）

* **行为序列与强迫交互**：
  1. 按同类 macOS 权限诱导序列，恶意进程在运行后常冒充 `com.apple.*` 系统服务或更新激活组件触发系统级授权弹窗，提示需要修改系统设置并要求用户输入本机账户密码。
  2. 进一步引导用户在「System Preferences（系统偏好设置）→ Security & Privacy（安全性与隐私）→ Privacy（隐私）→ Accessibility（辅助功能）」中解锁并勾选允许该伪装进程控制电脑，以获取跨窗口 UI 操控及后续防撤权能力。
  *(注：本阶段界面文案与截图来自同行为序列实验室真实系统界面参照，本样本静态字节中未包含前端弹窗文案。)*
* **真实诱骗原话 / 界面文案**：

> **【同序列 macOS 系统授权弹窗与隐私面板参照文案】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（“com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。”）
> * `"Allow the apps below to control your computer."` / `"Click the lock to make changes."`（“允许下面的应用控制您的电脑。” / “点按锁按钮以进行更改。”）

![阶段 2 实景（同序列系统授权参照）：冒充 com.apple.* 系统服务触发管理员密码授权弹窗](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 2 实景（同序列系统设置参照）：Security & Privacy 隐私面板 Accessibility 列表已勾选伪装进程控制权](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 3：LaunchAgents 持久化注册与防撤权自愈

* **行为序列与强迫交互**：
  1. 样本二进制中硬编码了用户级守护进程配置路径 `Library/LaunchAgents/iwebupdate[.]plist` 及多条 `launchctl` 控制指令。
  2. 通过 `_system` / `_popen` 调用执行 `launchctl unload`、`launchctl load` 与 `launchctl start iWebUpdate`（并将标准输出与错误输出静默重定向至 `/dev/null`），完成自启动注册；即使后台进程被终止或卸载，也可借助 `launchctl load/start` 重新拉起，维持持久化驻留与抗移除能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：宿主环境探测与仿苹果云端 C2 加密回连

* **行为序列与强迫交互**：
  1. 载荷调用 `_sysctl` 获取宿主机系统与环境信息。
  2. 借助 `libcurl`（`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_escape`）向仿冒云域名 `hxxps://iwebservicescloud[.]com/api/v0` 发起加密通信，用于接收远程指令或实施周期性数据回传（具体窃密目标数据在静态明文中未体现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与签名特征**：实样 `iWebUpdate` 为 161,624 字节的 64 位小端 Mach-O 可执行文件（魔数 `cffaedfe07000001`，架构 `x86_64`）；`bin_certs` 为空数组，完全未签名（`code_sig.signed=false`、`id=N/A`）。
* **关键导入符号**：`_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_escape`、`_popen`、`_system`、`_sysctl`。
* **明文行为字符串与持久化锚点**：
  * `launchctl unload %s >/dev/null 2>&1`
  * `launchctl load %s >/dev/null 2>&1`
  * `launchctl start iWebUpdate >/dev/null 2>&1`
  * `Library/LaunchAgents/iwebupdate[.]plist`
  * `hxxps://iwebservicescloud[.]com/api/v0`
  * `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`（通用 Apple PropertyList DOCTYPE 头，用于构造或解析 plist 配置）
* **静态与动态分析边界**：`libcurl` C2 回连端点、`launchctl` 卸载/重载/启动命令行、`LaunchAgents` 路径及无签名状态均由本地二进制字节与符号表直接证实；前端假更新弹窗外观、逐字诱骗文案以及实际窃密目标（如钥匙串或钱包文件等）未出现在静态明文中，需结合动态运行观测补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部新增网页链接（本案基于 Objective-See 本地恶意样本归档与静态逆向实测整理）
* **真实下载样本**：
  * 样本 SHA-256：`3e66e664b05b695b0b018d3539412e6643d036c6d1000e03b399986252bddbfb`（归档包 SHA-256：`91959fe6b5a5d0f687982177beff50a66f8dca9bd0b3eb3d93946a90f7ab7d49`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.iWebUpdate_3e66e664b05b_iWebUpdate.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.iWebUpdate_3e66e664b05b695b.bin`
  * 本地解包实体与原档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3e66e664b05b695b\iWebUpdate`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\iWebUpdate.zip`
