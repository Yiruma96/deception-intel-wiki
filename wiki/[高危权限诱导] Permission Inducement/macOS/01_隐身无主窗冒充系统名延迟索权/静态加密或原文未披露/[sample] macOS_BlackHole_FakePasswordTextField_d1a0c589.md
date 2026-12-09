# [sample] macOS BlackHole（Musminim）远控木马系统伪装与后台截屏监控样本分析（d1a0c589）

* **攻击类型**：高危权限诱导（兼及家族参考型密码框诱导） · macOS 远控木马伪装系统更新器与后台屏幕录制/截屏监控（`OSX.BlackHole` / `Musminim` 家族）
* **活跃时间与地区**：未在原始情报与样本元数据中披露具体活跃时间、地区与感染规模（来源池：`ObjectiveSee_Local`）
* **涉事软件与样本**：
  * **恶意家族与归档名**：`OSX.BlackHole`（别名 `Musminim`），原始归档名 `BlackHole (Musminim).zip`，解包主载荷名 `BlackHole`
  * **本地落盘伪装路径**：`/Applications/.JavaUpdater/`（冒充 Java 更新器），隐藏数据与截屏输出路径 `/Applications/.JavaUpdater/.Data/Screen.png`
  * **载体形态与签名**：`4,831,572` 字节 Universal Fat Mach-O（含 `ppc`、`i386` 架构，magic `cafebabe00000002`），基于 `Xojo` / `Carbon` 框架编译；`code_sig.signed=false`，无签名证书链（`bin_certs` 为空，`id=N/A`）
  * **主载荷 SHA-256**：`d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a`
  * **归档包 SHA-256**：`678119c8a631a7a0f7af2c9a26bcf12cb3e549f9a8069f08f428f64fa24d219f`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.BlackHole_d1a0c589b3ac_BlackHole (Musminim).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.BlackHole_d1a0c589b3ac3362.bin`
  * **本地解包实样路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d1a0c589b3ac3362\BlackHole`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递伪装与无签名二进制落地

* **行为序列与强迫交互**：
  1. 样本以 `BlackHole (Musminim).zip` 形态分发，内部包含 `4.83 MB`（`4,831,572` 字节）的 `ppc`/`i386` Universal Fat 可执行文件 `BlackHole`。
  2. 该可执行文件完全未签名（`signed=false`、无代码签名证书链），借助开发辅助工具或命令行安装引导等场景诱导目标执行后，在本地伪装为 `/Applications/.JavaUpdater/`（冒充合法 Java 更新组件）驻留，并在其下创建隐藏目录 `.Data` 用于存放采集产物。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

![阶段 1 实景（同行为序列诱导场景参照）：面向开发者的终端命令行安装与授权引导页，诱导受害者复制执行命令并在弹出的授权窗中输入设备密码](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：系统环境与网络身份探测

* **行为序列与强迫交互**：
  1. 样本基于 `Carbon` 与 `Xojo` 框架编译，导入 `_SystemGetIPAddress`、`_SystemGetMACAddress`、`_SystemGetSubnetMask` 等系统网络接口符号以及 `Shell.Execute`、`Application.ExecutableFile` 等运行时能力。
  2. 运行时通过上述接口枚举受害主机的本地 IP 地址、MAC 物理地址与子网掩码，为后续远控识别与持久化回传提供环境指纹。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

#### 阶段 3：屏幕录制权限引导与假密码框家族分支边界

* **行为序列与强迫交互**：
  1. 为突破 macOS 对跨进程桌面画面捕获的限制，此类具备后台截屏能力的程序需诱导用户在「系统设置 → 隐私与安全性 → 屏幕录制（Screen Recording）」中授予长期录屏权限，绕过单次窗口选择器（Picker）约束。
  2. 在 `OSX.BlackHole (Musminim)` 同家族情报描述中，该远控木马支持按远控指令弹出自定义 `Password` TextField 输入窗诱导受害者输入系统口令，并伴随屏幕抓取与键盘监控能力；但对本 SHA-256 实样的静态字符串提取显示，二进制字符串面主要呈现 Xojo 运行时框架符号与截屏落盘命令，未直接检出假密码框明文弹窗文案或键盘记录 API 明文字符串（假密码框与键盘监听属家族级能力参考，需动态验证）。
* **真实诱骗原话 / 界面文案**：本样本静态字符串面未提取到弹窗或页面诱骗原话。

![阶段 3 实景（同行为序列权限引导参照）：macOS 应用权限引导与「Screen Recording（屏幕录制）」等 TCC 权限设置跳转弹窗参照](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 4：静默截屏落盘与远控外传

* **行为序列与强迫交互**：
  1. 本样本静态字节直接证实其调用系统截屏命令行工具，执行 `screencapture -x /Applications/.JavaUpdater/.Data/Screen.png`（`-x` 参数用于静音截屏、抑制快门提示音），将受害者当前桌面画面静默捕获并保存至隐藏伪装目录 `.Data`。
  2. 截图文件落盘后由远控主逻辑收集外传；本样本静态字符串表未直接暴露明文 C2 服务器地址。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与架构信息**：
  * 文件名 `BlackHole`，实测体积 `4,831,572` 字节，文件头 magic 为 `cafebabe00000002`（Universal Fat Mach-O），包含 `ppc` 与 `i386` 双架构，符号表计数 `sym_count=5550`。
  * 代码签名状态：`code_sig.signed=false`，证书链（`bin_certs`）为空，无可用签名标识。
* **实测高敏命令与框架符号**：
  * 实测明文高价值命令字符串：
    ```text
    screencapture -x /Applications/.JavaUpdater/.Data/Screen.png
    ```
  * 链接框架与导入 API 符号：`Carbon` 框架及 `_SystemGetIPAddress`、`_SystemGetMACAddress`、`_SystemGetSubnetMask`；`Xojo` 运行时框架符号 `Shell[.]Execute`、`Application[.]ExecutableFile[.]Get/Set`、`DragItem[.]PrivateRawData`。
* **静态分析边界说明**：
  * 静默截屏命令、`JavaUpdater/.Data` 隐匿路径、`Carbon` 网络枚举 API 及无签名 Universal Fat 结构均由本地字节直接证实；原情报提及的自定义 `Password` TextField 口令框、键盘监听及远控 C2 通信端点未在本样本静态明文字符串中检出。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告链接（本篇为本地落盘恶意样本静态逆向分析档案；原始情报来源池为 `ObjectiveSee_Local`，原关联主事件档案：`[[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限]`）。
* **真实下载样本**：
  * **主载荷 SHA-256**：`d1a0c589b3ac33626d47156aaa938be92ba3d6f889de5a6f62d4afe0ac2cf65a`
  * **原始归档包 SHA-256**：`678119c8a631a7a0f7af2c9a26bcf12cb3e549f9a8069f08f428f64fa24d219f`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.BlackHole_d1a0c589b3ac_BlackHole (Musminim).zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.BlackHole_d1a0c589b3ac3362.bin`
  * **本地归档与解包路径**：
    * 解包主载荷：[BlackHole](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d1a0c589b3ac3362/BlackHole)
    * 加密归档包（Objective-See，密码 `infect3d`）：[BlackHole (Musminim).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/BlackHole%20(Musminim).zip)
