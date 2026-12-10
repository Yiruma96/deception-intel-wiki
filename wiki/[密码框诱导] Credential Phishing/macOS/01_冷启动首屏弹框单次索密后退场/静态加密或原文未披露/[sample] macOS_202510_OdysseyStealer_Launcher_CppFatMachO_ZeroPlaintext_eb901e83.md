# [sample] macOS 2025-10 OdysseyStealer Launcher 184 KB C++ 通用胖二进制窃密器实样分析

* **攻击类型**：密码框诱导 · 极简 C++ 启动器拉起假系统密码框窃密
* **活跃时间与地区**：2025-10-13 首次捕获（MalwareBazaar 在野样本，标签 `machO, macOS, OdysseyStealer, V1`；原始档案未披露具体受影响国家/地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族 / 样本标识**：`OdysseyStealer`（`OdysseyStealer-MachO`）
  * **伪装名称 / 文件格式**：`Launcher`（184,096 字节 Universal Fat Mach-O，`x86_64` + `arm64` 双架构）
  * **签名与证书**：无开发者证书（`certs` 为空），采用临时自签名（`adhoc=true`，`signing_id`：`Launcher-5555494484705559c0ce438cb5e55e146f88ac9c`）
  * **C2 / 外联域名与高危权限**：编译期全字符串加密，静态未提取到明文 URL 或 C2
  * **SHA-256 哈希**：`eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732`
  * **本地样本总库路径**：
    * 原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OdysseyStealer-MachO_eb901e83388f_eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip`
    * 解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OdysseyStealer-MachO_eb901e83388f3ad0.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装启动器投递与 Gatekeeper 手动放行

* **行为序列与强迫交互**：
  1. 攻击者通过假破解/开源工具包内的 `Launcher` 主程序或终端命令粘贴入口投递该 184,096 字节的通用胖二进制文件（同时兼容 Intel `x86_64` 与 Apple Silicon `arm64` 架构）。
  2. 由于样本仅具备 ad-hoc 自签名且无 Apple 开发者证书，首次直接启动会触发 macOS Gatekeeper 拦截，需诱导受害者通过右键「打开」或系统设置「仍要打开」完成放行。
* **真实诱骗原话 / 界面文案**：原文未披露本样本对应的前端网页或命令行引导具体原话。

#### 阶段 2：静默内存解密与外部命令派生

* **行为序列与强迫交互**：
  1. `Launcher` 本身无任何可见 GUI 界面，静态可打印字符比例仅 `0.001`（共 141 条字符串且无明文行为串或 URL）。
  2. 程序在运行时于内存中解密载荷并调用唯一外部导入 API libc `_system`，通过 shell 派生命令（同族行为为拉起第二阶段载荷或调用 `osascript`）准备前置密码采集流程。
* **真实诱骗原话 / 界面文案**：启动器自身无独立可见 UI 文案。

#### 阶段 3：前置仿系统模态密码框套取登录口令（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 按照 OdysseyStealer 家族动态行为模式，由启动器拉起的主载荷或脚本在未展示任何正常软件功能前，率先弹出高仿 macOS `System Preferences` 的模态密码输入框。
  2. 弹窗以安装初始化、授权变更或安全组件校验为由要求用户输入 macOS 登录密码。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考假系统密码框文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（「系统偏好设置」想要进行更改。请输入密码以允许此操作。）

![阶段 3 实景（同家族/同序列真实界面参照）：灰色模态系统弹窗，左上角附橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：钥匙串与钱包窃密及假损坏尾窗退场（同家族行为序列参照）

* **行为序列与强迫交互**：
  1. 获取开机口令后，恶意载荷搜刮 macOS Keychain 钥匙串、Safari/Chrome 浏览器凭据、Apple Notes 与加密货币钱包文件并外传至 C2。
  2. 数据收割完毕后，前台弹出伪造的「应用已损坏建议推出磁盘映像」系统报错框，诱导受害者主动关闭并推出载体，掩盖后台窃密过程。
* **真实诱骗原话 / 界面文案**：

> **【同家族/同序列参考退场掩护弹窗文案（示例载体名 TinkaOTP）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（「“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。」）

![阶段 4 实景（同家族/同序列真实界面参照）：深色系统警告弹窗，左侧附黄色感叹号三角图标，正文提示应用已损坏且无法打开并建议推出磁盘映像，下方提供 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **通用胖二进制与极简依赖**：
  * 文件大小为 184,096 字节，文件头魔数为 `0xcafebabe`（Universal Fat Mach-O，包含 `x86_64` 与 `arm64` 双架构切片），仅包含 17 个 load command 与 15 个符号。
  * 动态库仅链接 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/libc++.1.dylib`，唯一导入执行 API 为 libc `_system`。
* **签名与字符串全加密对抗**：
  * CodeDirectory `signing_id` 为 `Launcher-5555494484705559c0ce438cb5e55e146f88ac9c`，`adhoc=true`，`certs` 为空。
  * 全部字符串共 141 条、`printable_ratio=0.001`，高价值行为字符串、UI 关键词及网络 URL 全部采用编译期加密隐藏，规避静态特征匹配。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于实样静态逆向的独立样本档案；院内关联事件页为 `[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`）。
* **真实下载样本**：
  * MalwareBazaar 收录实样（SHA-256：`eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732`）
  * 本地样本总库原始归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OdysseyStealer-MachO_eb901e83388f_eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip`
  * 本地样本总库解压载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OdysseyStealer-MachO_eb901e83388f3ad0.macho`
  * 语料归档本地路径：[eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/eb901e83388f3ad0/eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.macho) / [eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/eb901e83388f3ad0/eb901e83388f3ad0b75adc1c4a66b3ea5066933e340ab598823a3614692ee732.zip)
