# [sample] macOS_Eleanor_PlatypusTorDroplet_5c16f532（Backdoor.MAC.Eleanor：Platypus封装EasyDoc拖拽转换器静默部署Tor洋葱远控与WebShell）

* **攻击类型**：macOS 木马化实用工具与高危权限级联诱导（Platypus Droplet 封装 · 管理员授权与辅助功能设备控制持久化 · Tor 隐藏服务远控后门）
* **活跃时间与地区**：历史在野 macOS 后门家族（Objective-See 样本库归档 `Eleanor.zip`，原档案未披露具体首发年份、地区及感染总量）；主载荷 `conn` 体积 `4,162,888` 字节（4.16 MB）
* **涉事软件与样本**：伪装应用 `EasyDoc Converter.app`（Bundle ID `org.AllFormatsMedia.EasyDocConverter`，显示名称 `EasyDoc Converter`，`LSUIElement=False`），使用合法打包工具 `Platypus-4.9`（`DropSuffixes=['*']`、`ScriptInterpreter: /bin/sh`）封装；恶意家族 `OSX.Eleanor`（`Backdoor.MAC.Eleanor`）；主载荷 `conn`（Mach-O x86_64，无代码签名 `signed=false`）；隐藏服务路径 `/Users/$USER/Library/.dropbox/sync/hs/hostname`、`check_hostname` 脚本；外传信道 Pastebin 与 Tor 洋葱隐蔽服务（二进制内置 Tor 参考链接 `hxxps://www[.]torproject[.]org/`、`hxxps://trac[.]torproject[.]org/8742`）；主载荷 SHA-256 `5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad`；归档包 SHA-256 `6fe666ed0420e548a8ad177ca3df40fe1d5f7ddd4dfdbd1b99423d7d32c250c7`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Eleanor_5c16f53276cc_Eleanor.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Eleanor_5c16f53276cc4ef2.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：木马化实用工具上架分发与表层掩护

* **行为序列与强迫交互**：
  1. 攻击者使用合法应用打包器 `Platypus-4.9` 将恶意 Bash 脚本与 Tor 后门载荷封装为看似正常的拖拽式文档转换工具 `EasyDoc Converter.app`，上架知名 Mac 软件下载站供用户搜索下载。
  2. 用户启动应用后，Droplet 呈现出正常的文档转换工具窗口与进度反馈界面作为掩护（结合同族分析），一旦用户将文档拖入工具窗口，即在后台悄然触发安装逻辑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以免费拖拽式文档格式转换器「EasyDoc Converter」及组件安装/更新为诱饵，吸引用户下载执行并通过正常转换窗口掩护后台部署（同行为序列亦常见引导开发人员或用户执行脚本与放行终端高敏权限）。

![阶段 1 实景（同行为序列实拍参考）：针对开发者或实用工具用户的命令行与系统密码授权引导界面](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：未签名载荷运行与管理员授权密码诱导

* **行为序列与强迫交互**：
  1. 该样本二进制完全未签名（`signed=false`、`certs=[]`），依靠实用工具外观及 `Platypus` 封装结构混入终端环境。
  2. 基于 `Platypus` 提供的「以管理员身份运行」授权模式及同族分析，应用运行后以「安装/更新组件」等名义触发系统级管理员授权密码框，诱导用户输入当前账户密码确认提权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以「安装/更新组件」或管理员运行确认名义请求用户输入系统账户密码，从而完成系统级提权授权。

![阶段 2 实景（同行为序列实拍参考）：macOS 系统授权弹窗，伪装为 `com.apple.*` 系统服务请求更改并要求输入密码允许此操作](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：隐匿服务部署、持久化与辅助功能控制级联

* **行为序列与强迫交互**：
  1. 获得执行权限后，载荷通过 `_execve` 拉起 `conn` Tor 组件（`4,162,888` 字节）及子脚本，结合 `_dlopen` 动态加载模块，并调用 `_ptrace` 与 `_sysctl` 执行反调试与运行环境侦察。
  2. 脚本在 `/Users/$USER/Library/.dropbox/sync/hs/hostname` 仿冒 Dropbox 目录创建隐藏路径部署 Tor 隐蔽服务与 SOCKS 代理，并通过 `LaunchAgents` 等机制驻留后台。
  3. 在同类设备控制级联诱导序列中，伪装组件在系统「Security & Privacy → Privacy → Accessibility（辅助功能）」获授电脑控制权后，可进一步借助跨窗脚本实现权限自保与防撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同行为序列实拍参考）：macOS 系统设置 Security & Privacy 的 Privacy 页 Accessibility 列表，展示伪装系统组件已获勾选允许控制电脑](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：Tor 洋葱远控信道回传与 WebShell 接管

* **行为序列与强迫交互**：
  1. `check_hostname` 脚本从 `.dropbox/sync/hs/hostname` 读取生成的 `.onion` 隐藏服务地址，加密后推送至 Pastebin 供攻击者获取接入点。
  2. 攻击者经 Tor 隐藏服务绕过本地入站防火墙直连 `conn` 后门及部署的 WebShell 远程控制面，实施远程命令执行、文件窃取与摄像头偷拍等长期控制操作（注：本地单独拆解的 `conn` 二进制仅直接静态实证 Tor 组件、`execve/dlopen/ptrace/sysctl` 导入及无签名状态，上述 `Platypus-4.9`、`.dropbox` 路径与 WebShell 完整链路来源于原归档 `Eleanor.zip` 套件及同族分析）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地主载荷 `conn` 二进制静态实证**：
  * 形态与体积：`4,162,888` 字节 x86_64 Mach-O（魔数 `cffaedfe07000001`），代码签名字段 `signed=false`、`certs=[]`（完全未签名）。
  * 关键系统 API 导入符号：`_execve`（拉起 Tor 与脚本子进程）、`_dlopen`（动态加载组件）、`_ptrace` 与 `_sysctl`（反调试检测与系统信息探测）。
  * 嵌入 URL 与静态边界：二进制内部无 ObjC 类/方法及明文 UI 字符串，但静态字符串表中检出 `hxxps://www[.]torproject[.]org/` 与 `hxxps://trac[.]torproject[.]org/8742` 官方文档链接，印证其内嵌 Tor 引擎组件；动态生成的 `.onion` C2 地址不在静态字符串中。
* **`Eleanor.zip` 归档封装与隐藏路径特征**：
  * `AppSettings.plist` 保留 `Creator: Platypus-4.9`、`DropSuffixes=['*']`、`ScriptInterpreter: /bin/sh`、`org.AllFormatsMedia.EasyDocConverter`（`LSUIElement=False`）。
  * 载荷利用仿云盘隐藏目录 `/Users/$USER/Library/.dropbox/sync/hs/hostname` 存放 Tor 隐藏服务私钥与洋葱域名，配合 `check_hostname` 脚本实现 C2 节点动态外传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部独立网页报告链接（本篇为基于本地 Objective-See 实样与同族技术分析归档的单包独立分析档案）。
* **真实下载样本**：
  * Objective-See 归档样本（`Eleanor.zip` / `Eleanor/EasyDoc Converter.app/Contents/Resources/sync/conn`）：主载荷 SHA-256 `5c16f53276cc4ef281e82febeda254d5a80cd2a0d5d2cd400a3e9f4fc06e28ad`，归档包 SHA-256 `6fe666ed0420e548a8ad177ca3df40fe1d5f7ddd4dfdbd1b99423d7d32c250c7`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Eleanor_5c16f53276cc_Eleanor.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Eleanor_5c16f53276cc4ef2.bin`
  * 原本地解包及加密归档路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5c16f53276cc4ef2\conn`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Eleanor.zip`
